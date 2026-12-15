# Декодирование и чтение — 1

Декодирование и чтение — библиотеки Apache APR-util, CMP, MPack, QCBOR и TinyCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L646) | Чтение и запись MessagePack через функции ввода-вывода, переданные вызывающим кодом. |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L2756) | Чтение и запись MessagePack, теги и деревья. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L548) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L8508) | Кодирование и декодирование CBOR с поддержкой семантических тегов. |
| TinyCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L15287) | Компактный кодер и декодер CBOR с буферами вызывающего и явными результатами ошибок. |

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

- [`document\binary\QCBORDecode_EnterArray`](../../docs/core_catalog/bindings/document.lm2#L10370)

  Введите array для декодирования в ограниченном режиме.

  **Форма вызова [`QCBORDecode_EnterArray`](../../docs/core_catalog/bindings/document.lm2#L10370):**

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

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2256) · [LMX adapter: document.lm2:10359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10359)

  Источник: [qcbor_spiffy_decode.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-650) · [LMX adapter: document.lm2:10359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10359) · [qcbor_spiffy_decode.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-705) · [LMX adapter: document.lm2:10359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10359)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a6c23271a94b39e4).

  <a id="reading-method-capi_a6c23271a94b39e4"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document\binary\QCBORDecode_EnterArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9779)

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  **Форма вызова [`QCBORDecode_EnterArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9779):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterArrayFromMapN(input_pMe input_uLabel)
  ```

  **Реализация C:** [qcbor_decode.c:4116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4116)

  Источник: [qcbor_decode.c:4112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4112) · [qcbor_spiffy_decode.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-708) · [LMX adapter: document.lm2:9772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9772)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_84785822a1b275a1).

  <a id="reading-method-capi_84785822a1b275a1"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document\binary\QCBORDecode_EnterArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9235)

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  **Форма вызова [`QCBORDecode_EnterArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9235):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterArrayFromMapSZ(input_pMe input_szLabel)
  ```

  **Реализация C:** [qcbor_decode.c:4131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4131)

  Источник: [qcbor_decode.c:4127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4127) · [qcbor_spiffy_decode.h:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-711) · [LMX adapter: document.lm2:9228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9228)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_72788ab6dad08ce3).

  <a id="reading-method-capi_72788ab6dad08ce3"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document\binary\QCBORDecode_EnterBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L10927)

  Декодируйте некоторую байтовую string CBOR.

  **Форма вызова [`QCBORDecode_EnterBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L10927):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterBstrWrapped(input_pCtx input_uTagRequirement input_pBstr)
  ```

  **Реализация C:** [qcbor_decode.c:4451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4451)

  Источник: [qcbor_spiffy_decode.h:1950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1950) · [LMX adapter: document.lm2:10900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10900) · [qcbor_spiffy_decode.h:2002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2002) · [LMX adapter: document.lm2:10900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10900)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2928f73f1a1cb071).

  <a id="reading-method-capi_2928f73f1a1cb071"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapN`](../../docs/core_catalog/bindings/document.lm2#L10136)

  **Форма вызова [`QCBORDecode_EnterBstrWrappedFromMapN`](../../docs/core_catalog/bindings/document.lm2#L10136):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterBstrWrappedFromMapN(input_pCtx input_nLabel input_uTagRequirement input_pBstr)
  ```

  **Реализация C:** [qcbor_decode.c:4467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4467)

  Источник: [qcbor_spiffy_decode.h:2007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2007) · [LMX adapter: document.lm2:10126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10126)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_01f4e009dbd3f7e3).

  <a id="reading-method-capi_01f4e009dbd3f7e3"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9585)

  **Форма вызова [`QCBORDecode_EnterBstrWrappedFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9585):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterBstrWrappedFromMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pBstr)
  ```

  **Реализация C:** [qcbor_decode.c:4483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4483)

  Источник: [qcbor_spiffy_decode.h:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2013) · [LMX adapter: document.lm2:9575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9575)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b37ed48811b60e79).

  <a id="reading-method-capi_b37ed48811b60e79"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\QCBORDecode_EnterMap`](../../docs/core_catalog/bindings/document.lm2#L10396)

  Введите карту для расшифровки и поиска.

  **Форма вызова [`QCBORDecode_EnterMap`](../../docs/core_catalog/bindings/document.lm2#L10396):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterMap(input_pCtx input_pItem)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2251) · [LMX adapter: document.lm2:10359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10359)

  Источник: [qcbor_spiffy_decode.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-796) · [LMX adapter: document.lm2:10359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10359) · [qcbor_spiffy_decode.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-851) · [LMX adapter: document.lm2:10359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10359)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_68d6dd2a23e4c6ca).

  <a id="reading-method-capi_68d6dd2a23e4c6ca"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_EnterMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9756)

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  **Форма вызова [`QCBORDecode_EnterMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9756):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterMapFromMapN(input_pCtx input_nLabel)
  ```

  **Реализация C:** [qcbor_decode.c:4079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4079)

  Источник: [qcbor_decode.c:4075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4075) · [qcbor_spiffy_decode.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-854) · [LMX adapter: document.lm2:9749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9749)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_aac9a0f6db3def5a).

  <a id="reading-method-capi_aac9a0f6db3def5a"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_EnterMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9212)

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  **Форма вызова [`QCBORDecode_EnterMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9212):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterMapFromMapSZ(input_pCtx input_szLabel)
  ```

  **Реализация C:** [qcbor_decode.c:4096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4096)

  Источник: [qcbor_decode.c:4092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4092) · [qcbor_spiffy_decode.h:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-857) · [LMX adapter: document.lm2:9205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9205)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6879d6e6fc80f44e).

  <a id="reading-method-capi_6879d6e6fc80f44e"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_ExitArray`](../../docs/core_catalog/bindings/document.lm2#L13975)

  Выйти из array, который был введен.

  **Форма вызова [`QCBORDecode_ExitArray`](../../docs/core_catalog/bindings/document.lm2#L13975):**

  ```lm2
  document\binary\qcbor\QCBORDecode_ExitArray(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2262) · [LMX adapter: document.lm2:13966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13966)

  Источник: [qcbor_spiffy_decode.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-714) · [LMX adapter: document.lm2:13966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13966) · [qcbor_spiffy_decode.h:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-732) · [LMX adapter: document.lm2:13966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13966)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0aca1ce275336039).

  <a id="reading-method-capi_0aca1ce275336039"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document\binary\QCBORDecode_ExitBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L13983)

  Был введен выход из CBOR, завернутого в bstr.

  **Форма вызова [`QCBORDecode_ExitBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L13983):**

  ```lm2
  document\binary\qcbor\QCBORDecode_ExitBstrWrapped(input_pCtx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:4499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4499)

  Источник: [qcbor_decode.c:4495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4495) · [qcbor_spiffy_decode.h:2019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2019) · [LMX adapter: document.lm2:13966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13966)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e5e2233ceb82b1b7).

  <a id="reading-method-capi_e5e2233ceb82b1b7"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\QCBORDecode_ExitMap`](../../docs/core_catalog/bindings/document.lm2#L13993)

  Выйдите из введенной карты.

  **Форма вызова [`QCBORDecode_ExitMap`](../../docs/core_catalog/bindings/document.lm2#L13993):**

  ```lm2
  document\binary\qcbor\QCBORDecode_ExitMap(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2268) · [LMX adapter: document.lm2:13966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13966)

  Источник: [qcbor_spiffy_decode.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-860) · [LMX adapter: document.lm2:13966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13966) · [qcbor_spiffy_decode.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-878) · [LMX adapter: document.lm2:13966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13966)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1d9b3ce434185c7f).

  <a id="reading-method-capi_1d9b3ce434185c7f"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9811)

  **Форма вызова [`QCBORDecode_GetArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9811):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetArrayFromMapN(input_pCtx input_nLabel input_pItem input_pEncodedCBOR)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2300) · [LMX adapter: document.lm2:9801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9801)

  Источник: [qcbor_spiffy_decode.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-784) · [LMX adapter: document.lm2:9801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9801)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_dfccf4ca4e04e607).

  <a id="reading-method-capi_dfccf4ca4e04e607"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9267)

  **Форма вызова [`QCBORDecode_GetArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9267):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetArrayFromMapSZ(input_pCtx input_szLabel input_pItem input_pEncodedCBOR)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2316) · [LMX adapter: document.lm2:9257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9257)

  Источник: [qcbor_spiffy_decode.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-790) · [LMX adapter: document.lm2:9257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9257)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_106eec530b745175).

  <a id="reading-method-capi_106eec530b745175"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetB64InMapN`](../../docs/core_catalog/bindings/document.lm2#L10114)

  **Форма вызова [`QCBORDecode_GetB64InMapN`](../../docs/core_catalog/bindings/document.lm2#L10114):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64InMapN(input_pCtx input_nLabel input_uTagRequirement input_pB64Text)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2832) · [LMX adapter: document.lm2:10104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10104)

  Источник: [qcbor_spiffy_decode.h:1777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1777) · [LMX adapter: document.lm2:10104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10104)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ef0e3b8ac8d35bdb).

  <a id="reading-method-capi_ef0e3b8ac8d35bdb"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetB64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9563)

  **Форма вызова [`QCBORDecode_GetB64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9563):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64InMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pB64Text)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2848) · [LMX adapter: document.lm2:9553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9553)

  Источник: [qcbor_spiffy_decode.h:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1783) · [LMX adapter: document.lm2:9553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9553)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b341e277a9e0c08c).

  <a id="reading-method-capi_b341e277a9e0c08c"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetB64URLInMapN`](../../docs/core_catalog/bindings/document.lm2#L10122)

  **Форма вызова [`QCBORDecode_GetB64URLInMapN`](../../docs/core_catalog/bindings/document.lm2#L10122):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64URLInMapN(input_pCtx input_nLabel input_uTagRequirement input_pB64Text)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2879) · [LMX adapter: document.lm2:10104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10104)

  Источник: [qcbor_spiffy_decode.h:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1814) · [LMX adapter: document.lm2:10104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10104)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_63a3d6d4803e202d).

  <a id="reading-method-capi_63a3d6d4803e202d"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetB64URLInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9571)

  **Форма вызова [`QCBORDecode_GetB64URLInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9571):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64URLInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pB64Text)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2895) · [LMX adapter: document.lm2:9553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9553)

  Источник: [qcbor_spiffy_decode.h:1820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1820) · [LMX adapter: document.lm2:9553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9553)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b53fb4b2bbd70442).

  <a id="reading-method-capi_b53fb4b2bbd70442"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetBigFloatBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L10063)

  **Форма вызова [`QCBORDecode_GetBigFloatBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L10063):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatBigInMapN(input_pCtx input_nLabel input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  **Реализация C:** [qcbor_decode.c:7309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7309)

  Источник: [qcbor_spiffy_decode.h:1694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1694) · [LMX adapter: document.lm2:10046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10046)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_911b17b72d9bfc62).

  <a id="reading-method-capi_911b17b72d9bfc62"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetBigFloatBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9520)

  **Форма вызова [`QCBORDecode_GetBigFloatBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9520):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatBigInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  **Реализация C:** [qcbor_decode.c:7342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7342)

  Источник: [qcbor_spiffy_decode.h:1703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1703) · [LMX adapter: document.lm2:9503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9503)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a74b2b12c64faf8e).

  <a id="reading-method-capi_a74b2b12c64faf8e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetBigFloatInMapN`](../../docs/core_catalog/bindings/document.lm2#L10280)

  **Форма вызова [`QCBORDecode_GetBigFloatInMapN`](../../docs/core_catalog/bindings/document.lm2#L10280):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  **Реализация C:** [qcbor_decode.c:7219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7219)

  Источник: [qcbor_spiffy_decode.h:1646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1646) · [LMX adapter: document.lm2:10269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10269)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2188b27a74c9fdc2).

  <a id="reading-method-capi_2188b27a74c9fdc2"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetBigFloatInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9729)

  **Форма вызова [`QCBORDecode_GetBigFloatInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9729):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  **Реализация C:** [qcbor_decode.c:7248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7248)

  Источник: [qcbor_spiffy_decode.h:1653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1653) · [LMX adapter: document.lm2:9718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9718)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2a9603369b985c79).

  <a id="reading-method-capi_2a9603369b985c79"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetBignumInMapN`](../../docs/core_catalog/bindings/document.lm2#L10233)

  **Форма вызова [`QCBORDecode_GetBignumInMapN`](../../docs/core_catalog/bindings/document.lm2#L10233):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBignumInMapN(input_pCtx input_nLabel input_uTagRequirement input_pValue input_pbIsNegative)
  ```

  **Реализация C:** [qcbor_decode.c:4979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4979)

  Источник: [qcbor_spiffy_decode.h:1457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1457) · [LMX adapter: document.lm2:10221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10221)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_08e421a21f242338).

  <a id="reading-method-capi_08e421a21f242338"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetBignumInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9682)

  **Форма вызова [`QCBORDecode_GetBignumInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9682):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBignumInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pValue input_pbIsNegative)
  ```

  **Реализация C:** [qcbor_decode.c:5002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5002)

  Источник: [qcbor_spiffy_decode.h:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1464) · [LMX adapter: document.lm2:9670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9670)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d7edbfc5536ee5b3).

  <a id="reading-method-capi_d7edbfc5536ee5b3"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetBinaryUUIDInMapN`](../../docs/core_catalog/bindings/document.lm2#L10200)

  **Форма вызова [`QCBORDecode_GetBinaryUUIDInMapN`](../../docs/core_catalog/bindings/document.lm2#L10200):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBinaryUUIDInMapN(input_pCtx input_nLabel input_uTagRequirement input_pUUID)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:3036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-3036) · [LMX adapter: document.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10190)

  Источник: [qcbor_spiffy_decode.h:1937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1937) · [LMX adapter: document.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10190)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c36eb74f122f813a).

  <a id="reading-method-capi_c36eb74f122f813a"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetBinaryUUIDInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9649)

  **Форма вызова [`QCBORDecode_GetBinaryUUIDInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9649):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBinaryUUIDInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pUUID)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:3052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-3052) · [LMX adapter: document.lm2:9639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9639)

  Источник: [qcbor_spiffy_decode.h:1943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1943) · [LMX adapter: document.lm2:9639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9639)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5cdc575c2bfcd25f).

  <a id="reading-method-capi_5cdc575c2bfcd25f"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetBoolInMapN`](../../docs/core_catalog/bindings/document.lm2#L9884)

  **Форма вызова [`QCBORDecode_GetBoolInMapN`](../../docs/core_catalog/bindings/document.lm2#L9884):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBoolInMapN(input_pCtx input_nLabel input_pbBool)
  ```

  **Реализация C:** [qcbor_decode.c:4579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4579)

  Источник: [qcbor_spiffy_decode.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1144) · [LMX adapter: document.lm2:9876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9876)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_834b21dd3cd1a045).

  <a id="reading-method-capi_834b21dd3cd1a045"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetBoolInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9341)

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  **Форма вызова [`QCBORDecode_GetBoolInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9341):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBoolInMapSZ(input_pCtx input_szLabel input_pbBool)
  ```

  **Реализация C:** [qcbor_decode.c:4593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4593)

  Источник: [qcbor_decode.c:4589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4589) · [qcbor_spiffy_decode.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1149) · [LMX adapter: document.lm2:9332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9332)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a7f35d7f0e950820).

  <a id="reading-method-capi_a7f35d7f0e950820"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetByteStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9832)

  **Форма вызова [`QCBORDecode_GetByteStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9832):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetByteStringInMapN(input_pCtx input_nLabel input_pBytes)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2541) · [LMX adapter: document.lm2:9824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9824)

  Источник: [qcbor_spiffy_decode.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-478) · [LMX adapter: document.lm2:9824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9824)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3c090c61e6666667).

  <a id="reading-method-capi_3c090c61e6666667"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetByteStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9288)

  **Форма вызова [`QCBORDecode_GetByteStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9288):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetByteStringInMapSZ(input_pCtx input_szLabel input_pBytes)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2555) · [LMX adapter: document.lm2:9280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9280)

  Источник: [qcbor_spiffy_decode.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-483) · [LMX adapter: document.lm2:9280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9280)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e2b4c2e5e0bbe7f0).

  <a id="reading-method-capi_e2b4c2e5e0bbe7f0"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetDateStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L10150)

  **Форма вызова [`QCBORDecode_GetDateStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L10150):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDateStringInMapN(input_pCtx input_nLabel input_uTagRequirement input_pDateString)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2688) · [LMX adapter: document.lm2:10140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10140)

  Источник: [qcbor_spiffy_decode.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1254) · [LMX adapter: document.lm2:10140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10140)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7bb249e46163df25).

  <a id="reading-method-capi_7bb249e46163df25"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetDateStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9599)

  **Форма вызова [`QCBORDecode_GetDateStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9599):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDateStringInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pDateString)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2704) · [LMX adapter: document.lm2:9589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9589)

  Источник: [qcbor_spiffy_decode.h:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1260) · [LMX adapter: document.lm2:9589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9589)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c867b9752a83652e).

  <a id="reading-method-capi_c867b9752a83652e"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetDaysStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L10158)

  **Форма вызова [`QCBORDecode_GetDaysStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L10158):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDaysStringInMapN(input_pCtx input_nLabel input_uTagRequirement input_pDateString)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2735) · [LMX adapter: document.lm2:10140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10140)

  Источник: [qcbor_spiffy_decode.h:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1290) · [LMX adapter: document.lm2:10140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10140)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a465f4c36b50bb92).

  <a id="reading-method-capi_a465f4c36b50bb92"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetDaysStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9607)

  **Форма вызова [`QCBORDecode_GetDaysStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9607):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDaysStringInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pDateString)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2751) · [LMX adapter: document.lm2:9589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9589)

  Источник: [qcbor_spiffy_decode.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1296) · [LMX adapter: document.lm2:9589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9589)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6b38df4a184f64e1).

  <a id="reading-method-capi_6b38df4a184f64e1"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L10083)

  **Форма вызова [`QCBORDecode_GetDecimalFractionBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L10083):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionBigInMapN(input_pCtx input_nLabel input_uTagRequirement input_MantissaBuffer input_pbMantissaIsNegative input_pbIsNegative input_pnExponent)
  ```

  **Реализация C:** [qcbor_decode.c:7124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7124)

  Источник: [qcbor_spiffy_decode.h:1594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1594) · [LMX adapter: document.lm2:10067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10067)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ba9538e5e36ec1a0).

  <a id="reading-method-capi_ba9538e5e36ec1a0"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9532)

  **Форма вызова [`QCBORDecode_GetDecimalFractionBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9532):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionBigInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  **Реализация C:** [qcbor_decode.c:7158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7158)

  Источник: [qcbor_spiffy_decode.h:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1603) · [LMX adapter: document.lm2:9503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9503)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_99f1713232cc2a93).

  <a id="reading-method-capi_99f1713232cc2a93"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetDecimalFractionInMapN`](../../docs/core_catalog/bindings/document.lm2#L10289)

  **Форма вызова [`QCBORDecode_GetDecimalFractionInMapN`](../../docs/core_catalog/bindings/document.lm2#L10289):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  **Реализация C:** [qcbor_decode.c:7034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7034)

  Источник: [qcbor_spiffy_decode.h:1527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1527) · [LMX adapter: document.lm2:10269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10269)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b5bb981e04cc1f85).

  <a id="reading-method-capi_b5bb981e04cc1f85"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetDecimalFractionInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9744)

  **Форма вызова [`QCBORDecode_GetDecimalFractionInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9744):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionInMapSZ(input_pMe input_szLabel input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  **Реализация C:** [qcbor_decode.c:7063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7063)

  Источник: [qcbor_spiffy_decode.h:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1534) · [LMX adapter: document.lm2:9733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9733)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_48aee0961251bbd0).

  <a id="reading-method-capi_48aee0961251bbd0"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L9927)

  **Форма вызова [`QCBORDecode_GetDoubleConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L9927):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvertAllInMapN(input_pCtx input_nLabel input_uConvertTypes input_pdValue)
  ```

  **Реализация C:** [qcbor_decode.c:6635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6635)

  Источник: [qcbor_spiffy_decode.h:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-635) · [LMX adapter: document.lm2:9917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9917)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_4a600a216af48471).

  <a id="reading-method-capi_4a600a216af48471"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9384)

  **Форма вызова [`QCBORDecode_GetDoubleConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9384):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvertAllInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pdValue)
  ```

  **Реализация C:** [qcbor_decode.c:6668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6668)

  Источник: [qcbor_spiffy_decode.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-641) · [LMX adapter: document.lm2:9374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9374)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_811c49839eea803e).

  <a id="reading-method-capi_811c49839eea803e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9935)

  **Форма вызова [`QCBORDecode_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9935):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pdValue)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2466) · [LMX adapter: document.lm2:9917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9917)

  Источник: [qcbor_spiffy_decode.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-594) · [LMX adapter: document.lm2:9917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9917)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0552689181f9a7f1).

  <a id="reading-method-capi_0552689181f9a7f1"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9392)

  **Форма вызова [`QCBORDecode_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9392):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pdValue)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2480) · [LMX adapter: document.lm2:9374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9374)

  Источник: [qcbor_spiffy_decode.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-600) · [LMX adapter: document.lm2:9374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9374)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_db27994ce0e48d67).

  <a id="reading-method-capi_db27994ce0e48d67"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetDoubleInMapN`](../../docs/core_catalog/bindings/document.lm2#L9857)

  **Форма вызова [`QCBORDecode_GetDoubleInMapN`](../../docs/core_catalog/bindings/document.lm2#L9857):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleInMapN(input_pCtx input_nLabel input_pdValue)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2500) · [LMX adapter: document.lm2:9849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9849)

  Источник: [qcbor_spiffy_decode.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-547) · [LMX adapter: document.lm2:9849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9849)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c2df94aaed52fd87).

  <a id="reading-method-capi_c2df94aaed52fd87"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetDoubleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9313)

  **Форма вызова [`QCBORDecode_GetDoubleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9313):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleInMapSZ(input_pCtx input_szLabel input_pdValue)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2511) · [LMX adapter: document.lm2:9305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9305)

  Источник: [qcbor_spiffy_decode.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-552) · [LMX adapter: document.lm2:9305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9305)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3b67c2aa9cc2be09).

  <a id="reading-method-capi_3b67c2aa9cc2be09"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetEpochDateInMapN`](../../docs/core_catalog/bindings/document.lm2#L10264)

  Открытая function, см. заголовок файла qcbor/qcbor_spiffy_decode.h.

  **Форма вызова [`QCBORDecode_GetEpochDateInMapN`](../../docs/core_catalog/bindings/document.lm2#L10264):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDateInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnTime)
  ```

  **Реализация C:** [qcbor_decode.c:4761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4761)

  Источник: [qcbor_decode.c:4757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4757) · [qcbor_spiffy_decode.h:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1351) · [LMX adapter: document.lm2:10253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10253)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_02a1ddd2f526091c).

  <a id="reading-method-capi_02a1ddd2f526091c"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetEpochDateInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9713)

  Открытая function, см. заголовок файла qcbor/qcbor_spiffy_decode.h.

  **Форма вызова [`QCBORDecode_GetEpochDateInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9713):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDateInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pnTime)
  ```

  **Реализация C:** [qcbor_decode.c:4776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4776)

  Источник: [qcbor_decode.c:4772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4772) · [qcbor_spiffy_decode.h:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1357) · [LMX adapter: document.lm2:9702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9702)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0fa4bd328b692ff6).

  <a id="reading-method-capi_0fa4bd328b692ff6"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetEpochDaysInMapN`](../../docs/core_catalog/bindings/document.lm2#L10249)

  Открытая function, см. заголовок qcbor/qcbor_decode.h.

  **Форма вызова [`QCBORDecode_GetEpochDaysInMapN`](../../docs/core_catalog/bindings/document.lm2#L10249):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDaysInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnDays)
  ```

  **Реализация C:** [qcbor_decode.c:4857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4857)

  Источник: [qcbor_decode.c:4853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4853) · [qcbor_spiffy_decode.h:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1388) · [LMX adapter: document.lm2:10238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10238)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_db441bd5632fbb0b).

  <a id="reading-method-capi_db441bd5632fbb0b"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetEpochDaysInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9698)

  Открытая function, см. заголовок qcbor/qcbor_decode.h.

  **Форма вызова [`QCBORDecode_GetEpochDaysInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9698):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDaysInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pnDays)
  ```

  **Реализация C:** [qcbor_decode.c:4872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4872)

  Источник: [qcbor_decode.c:4868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4868) · [qcbor_spiffy_decode.h:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1394) · [LMX adapter: document.lm2:9687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9687)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f5f5771a986bcb2d).

  <a id="reading-method-capi_f5f5771a986bcb2d"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L9969)

  **Форма вызова [`QCBORDecode_GetInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L9969):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64ConvertAllInMapN(input_pCtx input_nLabel input_uConvertTypes input_pnValue)
  ```

  **Реализация C:** [qcbor_decode.c:5828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5828)

  Источник: [qcbor_spiffy_decode.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-343) · [LMX adapter: document.lm2:9958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9958)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1adb48ac336f51ca).

  <a id="reading-method-capi_1adb48ac336f51ca"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9426)

  **Форма вызова [`QCBORDecode_GetInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9426):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64ConvertAllInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pnValue)
  ```

  **Реализация C:** [qcbor_decode.c:5861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5861)

  Источник: [qcbor_spiffy_decode.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-349) · [LMX adapter: document.lm2:9415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9415)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ec5424325926d34e).

  <a id="reading-method-capi_ec5424325926d34e"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9978)

  **Форма вызова [`QCBORDecode_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9978):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pnValue)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2396) · [LMX adapter: document.lm2:9958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9958)

  Источник: [qcbor_spiffy_decode.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-288) · [LMX adapter: document.lm2:9958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9958)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3d48bfc090753083).

  <a id="reading-method-capi_3d48bfc090753083"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9435)

  **Форма вызова [`QCBORDecode_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9435):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pnValue)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2410) · [LMX adapter: document.lm2:9415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9415)

  Источник: [qcbor_spiffy_decode.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-294) · [LMX adapter: document.lm2:9415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9415)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_fadd33cdeb17846d).

  <a id="reading-method-capi_fadd33cdeb17846d"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L9871)

  **Форма вызова [`QCBORDecode_GetInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L9871):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64InMapN(input_pCtx input_nLabel input_pnValue)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2430) · [LMX adapter: document.lm2:9862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9862)

  Источник: [qcbor_spiffy_decode.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-235) · [LMX adapter: document.lm2:9862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9862)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ee64f8dd8efc3884).

  <a id="reading-method-capi_ee64f8dd8efc3884"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9327)

  **Форма вызова [`QCBORDecode_GetInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9327):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64InMapSZ(input_pCtx input_szLabel input_pnValue)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2441) · [LMX adapter: document.lm2:9318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9318)

  Источник: [qcbor_spiffy_decode.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-240) · [LMX adapter: document.lm2:9318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9318)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_cd03128b56f6de1f).

  <a id="reading-method-capi_cd03128b56f6de1f"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetItemInMapN`](../../docs/core_catalog/bindings/document.lm2#L10099)

  Получите элемент на карте по метке и type.

  **Форма вызова [`QCBORDecode_GetItemInMapN`](../../docs/core_catalog/bindings/document.lm2#L10099):**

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

  Источник: [qcbor_decode.c:3531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3531) · [qcbor_spiffy_decode.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-966) · [LMX adapter: document.lm2:10088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10088)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_01056ac818259299).

  <a id="reading-method-capi_01056ac818259299"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetItemInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9548)

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  **Форма вызова [`QCBORDecode_GetItemInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9548):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetItemInMapSZ(input_pCtx input_szLabel input_uQcborType input_pItem)
  ```

  **Реализация C:** [qcbor_decode.c:3574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3574)

  Источник: [qcbor_decode.c:3570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3570) · [qcbor_spiffy_decode.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1007) · [LMX adapter: document.lm2:9537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9537)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b66ba4262de31122).

  <a id="reading-method-capi_b66ba4262de31122"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetItemsInMap`](../../docs/core_catalog/bindings/document.lm2#L10355)

  Эффективно получайте несколько помеченных элементов с карты CBOR.

  **Форма вызова [`QCBORDecode_GetItemsInMap`](../../docs/core_catalog/bindings/document.lm2#L10355):**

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

  Источник: [qcbor_decode.c:3982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3982) · [qcbor_spiffy_decode.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1013) · [LMX adapter: document.lm2:10348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10348)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a9f0d8abb54d91b2).

  <a id="reading-method-capi_a9f0d8abb54d91b2"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetItemsInMapWithCallback`](../../docs/core_catalog/bindings/document.lm2#L10478)

  Получите сразу группу помеченных элементов с карты с помощью callback.

  **Форма вызова [`QCBORDecode_GetItemsInMapWithCallback`](../../docs/core_catalog/bindings/document.lm2#L10478):**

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

  Источник: [qcbor_decode.c:3992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3992) · [qcbor_spiffy_decode.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1094) · [LMX adapter: document.lm2:10467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10467)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3b10f3f342b58df9).

  <a id="reading-method-capi_3b10f3f342b58df9"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetMIMEMessageInMapN`](../../docs/core_catalog/bindings/document.lm2#L10217)

  **Форма вызова [`QCBORDecode_GetMIMEMessageInMapN`](../../docs/core_catalog/bindings/document.lm2#L10217):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMIMEMessageInMapN(input_pCtx input_nLabel input_uTagRequirement input_pMessage input_pbIsTag257)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2984) · [LMX adapter: document.lm2:10205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10205)

  Источник: [qcbor_spiffy_decode.h:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1899) · [LMX adapter: document.lm2:10205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10205)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ea5e1eb3196af387).

  <a id="reading-method-capi_ea5e1eb3196af387"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetMIMEMessageInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9666)

  **Форма вызова [`QCBORDecode_GetMIMEMessageInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9666):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMIMEMessageInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pMessage input_pbIsTag257)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:3002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-3002) · [LMX adapter: document.lm2:9654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9654)

  Источник: [qcbor_spiffy_decode.h:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1907) · [LMX adapter: document.lm2:9654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9654)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_89e0775921dbb7e4).

  <a id="reading-method-capi_89e0775921dbb7e4"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9819)

  **Форма вызова [`QCBORDecode_GetMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9819):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMapFromMapN(input_pCtx input_nLabel input_pItem input_pEncodedCBOR)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2347) · [LMX adapter: document.lm2:9801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9801)

  Источник: [qcbor_spiffy_decode.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-930) · [LMX adapter: document.lm2:9801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9801)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_fd9c983236d57170).

  <a id="reading-method-capi_fd9c983236d57170"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9275)

  **Форма вызова [`QCBORDecode_GetMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9275):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMapFromMapSZ(input_pCtx input_szLabel input_pItem input_pEncodedCBOR)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2363) · [LMX adapter: document.lm2:9257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9257)

  Источник: [qcbor_spiffy_decode.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-936) · [LMX adapter: document.lm2:9257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9257)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d5e71383d045ac66).

  <a id="reading-method-capi_d5e71383d045ac66"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetNullInMapN`](../../docs/core_catalog/bindings/document.lm2#L9762)

  **Форма вызова [`QCBORDecode_GetNullInMapN`](../../docs/core_catalog/bindings/document.lm2#L9762):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNullInMapN(input_pCtx input_nLabel)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2628) · [LMX adapter: document.lm2:9749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9749)

  Источник: [qcbor_spiffy_decode.h:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1168) · [LMX adapter: document.lm2:9749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9749)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_695e6a75d6ff24cd).

  <a id="reading-method-capi_695e6a75d6ff24cd"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetNullInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9218)

  **Форма вызова [`QCBORDecode_GetNullInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9218):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNullInMapSZ(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2636) · [LMX adapter: document.lm2:9205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9205)

  Источник: [qcbor_spiffy_decode.h:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1172) · [LMX adapter: document.lm2:9205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9205)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f5bd69e163543174).

  <a id="reading-method-capi_f5bd69e163543174"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetRegexInMapN`](../../docs/core_catalog/bindings/document.lm2#L10172)

  **Форма вызова [`QCBORDecode_GetRegexInMapN`](../../docs/core_catalog/bindings/document.lm2#L10172):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetRegexInMapN(input_pCtx input_nLabel input_uTagRequirement input_pRegex)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2927) · [LMX adapter: document.lm2:10162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10162)

  Источник: [qcbor_spiffy_decode.h:1849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1849) · [LMX adapter: document.lm2:10162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10162)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c7bc51f1783517d2).

  <a id="reading-method-capi_c7bc51f1783517d2"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetRegexInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9621)

  **Форма вызова [`QCBORDecode_GetRegexInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9621):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetRegexInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pRegex)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2943) · [LMX adapter: document.lm2:9611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9611)

  Источник: [qcbor_spiffy_decode.h:1855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1855) · [LMX adapter: document.lm2:9611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9611)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a140aa3aab0ab591).

  <a id="reading-method-capi_a140aa3aab0ab591"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetSimpleInMapN`](../../docs/core_catalog/bindings/document.lm2#L9912)

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  **Форма вызова [`QCBORDecode_GetSimpleInMapN`](../../docs/core_catalog/bindings/document.lm2#L9912):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetSimpleInMapN(input_pCtx input_nLabel input_puSimpleValue)
  ```

  **Реализация C:** [qcbor_decode.c:4668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4668)

  Источник: [qcbor_decode.c:4664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4664) · [qcbor_spiffy_decode.h:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1218) · [LMX adapter: document.lm2:9903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9903)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_04e2d4372bf0581d).

  <a id="reading-method-capi_04e2d4372bf0581d"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetSimpleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9369)

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  **Форма вызова [`QCBORDecode_GetSimpleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9369):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetSimpleInMapSZ(input_pCtx input_szLabel input_puSimpleValue)
  ```

  **Реализация C:** [qcbor_decode.c:4681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4681)

  Источник: [qcbor_decode.c:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4677) · [qcbor_spiffy_decode.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1223) · [LMX adapter: document.lm2:9360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9360)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7b6bcef90ca90c5c).

  <a id="reading-method-capi_7b6bcef90ca90c5c"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetTextStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9844)

  **Форма вызова [`QCBORDecode_GetTextStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9844):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetTextStringInMapN(input_pCtx input_nLabel input_pText)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2585) · [LMX adapter: document.lm2:9836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9836)

  Источник: [qcbor_spiffy_decode.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-508) · [LMX adapter: document.lm2:9836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9836)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b6d5d2cfd99dec7a).

  <a id="reading-method-capi_b6d5d2cfd99dec7a"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetTextStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9300)

  **Форма вызова [`QCBORDecode_GetTextStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9300):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetTextStringInMapSZ(input_pCtx input_szLabel input_pText)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2602) · [LMX adapter: document.lm2:9292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9292)

  Источник: [qcbor_spiffy_decode.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-513) · [LMX adapter: document.lm2:9292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9292)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2560018ff2cb1db7).

  <a id="reading-method-capi_2560018ff2cb1db7"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L10013)

  **Форма вызова [`QCBORDecode_GetUInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L10013):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertAllInMapN(input_pCtx input_nLabel input_uConvertTypes input_puValue)
  ```

  **Реализация C:** [qcbor_decode.c:6223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6223)

  Источник: [qcbor_spiffy_decode.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-446) · [LMX adapter: document.lm2:10002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10002)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_310a2dfb181804d0).

  <a id="reading-method-capi_310a2dfb181804d0"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9470)

  **Форма вызова [`QCBORDecode_GetUInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9470):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertAllInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_puValue)
  ```

  **Реализация C:** [qcbor_decode.c:6256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6256)

  Источник: [qcbor_spiffy_decode.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-452) · [LMX adapter: document.lm2:9459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9459)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9ad6ff6216da4f4d).

  <a id="reading-method-capi_9ad6ff6216da4f4d"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10022)

  **Форма вызова [`QCBORDecode_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10022):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_puValue)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2194) · [LMX adapter: document.lm2:10002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10002)

  Источник: [qcbor_spiffy_decode.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-415) · [LMX adapter: document.lm2:10002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10002)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8ca8f441ec027697).

  <a id="reading-method-capi_8ca8f441ec027697"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9479)

  **Форма вызова [`QCBORDecode_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9479):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_puValue)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2208) · [LMX adapter: document.lm2:9459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9459)

  Источник: [qcbor_spiffy_decode.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-421) · [LMX adapter: document.lm2:9459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9459)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_da46b3f11f7aa5ed).

  <a id="reading-method-capi_da46b3f11f7aa5ed"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetUInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L9898)

  **Форма вызова [`QCBORDecode_GetUInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L9898):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64InMapN(input_pCtx input_nLabel input_puValue)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2228) · [LMX adapter: document.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9889)

  Источник: [qcbor_spiffy_decode.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-375) · [LMX adapter: document.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9889)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2fb9c759a0a3e8e9).

  <a id="reading-method-capi_2fb9c759a0a3e8e9"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetUInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9355)

  **Форма вызова [`QCBORDecode_GetUInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9355):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64InMapSZ(input_pCtx input_szLabel input_puValue)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2239) · [LMX adapter: document.lm2:9346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9346)

  Источник: [qcbor_spiffy_decode.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-380) · [LMX adapter: document.lm2:9346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9346)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_563fe7284d056dfe).

  <a id="reading-method-capi_563fe7284d056dfe"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetURIInMapN`](../../docs/core_catalog/bindings/document.lm2#L10186)

  **Форма вызова [`QCBORDecode_GetURIInMapN`](../../docs/core_catalog/bindings/document.lm2#L10186):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetURIInMapN(input_pCtx input_nLabel input_uTagRequirement input_pURI)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2784) · [LMX adapter: document.lm2:10176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10176)

  Источник: [qcbor_spiffy_decode.h:1739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1739) · [LMX adapter: document.lm2:10176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10176)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6ccdaf0d4de17daa).

  <a id="reading-method-capi_6ccdaf0d4de17daa"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetURIInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9635)

  **Форма вызова [`QCBORDecode_GetURIInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9635):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetURIInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pURI)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2800) · [LMX adapter: document.lm2:9625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9625)

  Источник: [qcbor_spiffy_decode.h:1745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1745) · [LMX adapter: document.lm2:9625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9625)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_fb62d6ebba42dfff).

  <a id="reading-method-capi_fb62d6ebba42dfff"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetUndefinedInMapN`](../../docs/core_catalog/bindings/document.lm2#L9768)

  **Форма вызова [`QCBORDecode_GetUndefinedInMapN`](../../docs/core_catalog/bindings/document.lm2#L9768):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUndefinedInMapN(input_pCtx input_nLabel)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2655) · [LMX adapter: document.lm2:9749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9749)

  Источник: [qcbor_spiffy_decode.h:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1191) · [LMX adapter: document.lm2:9749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9749)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_90bbd4741ef9d6a1).

  <a id="reading-method-capi_90bbd4741ef9d6a1"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetUndefinedInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9224)

  **Форма вызова [`QCBORDecode_GetUndefinedInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9224):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUndefinedInMapSZ(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2663) · [LMX adapter: document.lm2:9205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9205)

  Источник: [qcbor_spiffy_decode.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1195) · [LMX adapter: document.lm2:9205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9205)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_26f242b70a10b3c6).

  <a id="reading-method-capi_26f242b70a10b3c6"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_Private_EnterBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L10850)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_EnterBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L10850):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_EnterBoundedMapOrArray(input_pCtx input_uType input_pItem)
  ```

  **Реализация C:** [qcbor_decode.c:4160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4160)

  Источник: [qcbor_spiffy_decode.h:2068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2068) · [LMX adapter: document.lm2:10841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10841) · [qcbor_spiffy_decode.h:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2070) · [LMX adapter: document.lm2:10841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10841)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5b008b01cfe3c1ed).

  <a id="reading-method-capi_5b008b01cfe3c1ed"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document\binary\QCBORDecode_Private_ExitBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L10788)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_ExitBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L10788):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_ExitBoundedMapOrArray(input_pCtx input_uType)
  ```

  **Реализация C:** [qcbor_decode.c:4299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4299)

  Источник: [qcbor_spiffy_decode.h:2074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2074) · [LMX adapter: document.lm2:10781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10781) · [qcbor_spiffy_decode.h:2076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2076) · [LMX adapter: document.lm2:10781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10781)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7a15f3ff18fbde70).

  <a id="reading-method-capi_7a15f3ff18fbde70"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9953)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9953):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetDoubleConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pdValue input_pItem)
  ```

  **Реализация C:** [qcbor_decode.c:6404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6404)

  Источник: [qcbor_spiffy_decode.h:2112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2112) · [LMX adapter: document.lm2:9940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9940) · [qcbor_spiffy_decode.h:2114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2114) · [LMX adapter: document.lm2:9940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9940)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f7b3fd051f9181b8).

  <a id="reading-method-capi_f7b3fd051f9181b8"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9410)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9410):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetDoubleConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pdValue input_pItem)
  ```

  **Реализация C:** [qcbor_decode.c:6433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6433)

  Источник: [qcbor_spiffy_decode.h:2120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2120) · [LMX adapter: document.lm2:9397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9397) · [qcbor_spiffy_decode.h:2122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2122) · [LMX adapter: document.lm2:9397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9397)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_eebb4071c7a5f6cc).

  <a id="reading-method-capi_eebb4071c7a5f6cc"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9997)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9997):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pnValue input_pItem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Почти общедоступный method декодирования числа и преобразования в int64_t (получастный).

  </details>

  **Реализация C:** [qcbor_decode.c:5617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5617)

  Источник: [qcbor_decode.c:5605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5605) · [qcbor_spiffy_decode.h:2087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2087) · [LMX adapter: document.lm2:9983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9983)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1d18962b5ec167d0).

  <a id="reading-method-capi_1d18962b5ec167d0"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9454)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9454):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pnValue input_pItem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Почти общедоступный method декодирования числа и преобразования в int64_t (получастный).

  </details>

  **Реализация C:** [qcbor_decode.c:5645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5645)

  Источник: [qcbor_decode.c:5633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5633) · [qcbor_spiffy_decode.h:2095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2095) · [LMX adapter: document.lm2:9440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9440)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f6d5c30954f1a357).

  <a id="reading-method-capi_f6d5c30954f1a357"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9796)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetTaggedStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9796):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetTaggedStringInMapN(input_pCtx input_nLabel input_TagSpec input_pString)
  ```

  **Реализация C:** [qcbor_decode.c:3944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3944)

  Источник: [qcbor_spiffy_decode.h:2158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2158) · [LMX adapter: document.lm2:9784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9784) · [qcbor_spiffy_decode.h:2160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2160) · [LMX adapter: document.lm2:9784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9784)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c80661fbe60b893c).

  <a id="reading-method-capi_c80661fbe60b893c"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9252)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetTaggedStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9252):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetTaggedStringInMapSZ(input_pCtx input_szLabel input_TagSpec input_pString)
  ```

  **Реализация C:** [qcbor_decode.c:3969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3969)

  Источник: [qcbor_spiffy_decode.h:2165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2165) · [LMX adapter: document.lm2:9240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9240) · [qcbor_spiffy_decode.h:2167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2167) · [LMX adapter: document.lm2:9240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9240)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2428de3807fdc886).

  <a id="reading-method-capi_2428de3807fdc886"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10041)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10041):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetUInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_puValue input_pItem)
  ```

  **Реализация C:** [qcbor_decode.c:6028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6028)

  Источник: [qcbor_spiffy_decode.h:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2051) · [LMX adapter: document.lm2:10027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10027) · [qcbor_spiffy_decode.h:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2053) · [LMX adapter: document.lm2:10027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10027)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b2b95ee9d6aa6758).

  <a id="reading-method-capi_b2b95ee9d6aa6758"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9498)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9498):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetUInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_puValue input_pItem)
  ```

  **Реализация C:** [qcbor_decode.c:6057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6057)

  Источник: [qcbor_spiffy_decode.h:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2060) · [LMX adapter: document.lm2:9484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9484) · [qcbor_spiffy_decode.h:2062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2062) · [LMX adapter: document.lm2:9484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9484)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3a96df8b7b7e60e0).

  <a id="reading-method-capi_3a96df8b7b7e60e0"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\cmp_read_array`](../../docs/core_catalog/bindings/document.lm2#L1717)

  Считывает array из бэкэнда

  **Форма вызова [`cmp_read_array`](../../docs/core_catalog/bindings/document.lm2#L1717):**

  ```lm2
  document\binary\cmp\cmp_read_array(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:2416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2416)

  Источник: [cmp.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-311) · [LMX adapter: document.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1708) · [cmp.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-312) · [LMX adapter: document.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1708)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_22f8817c61e3d3ba).

  <a id="reading-method-capi_22f8817c61e3d3ba"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document\binary\cmp_read_map`](../../docs/core_catalog/bindings/document.lm2#L1733)

  Считывает карту из бэкэнда

  **Форма вызова [`cmp_read_map`](../../docs/core_catalog/bindings/document.lm2#L1733):**

  ```lm2
  document\binary\cmp\cmp_read_map(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2434)

  Источник: [cmp.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-314) · [LMX adapter: document.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1708) · [cmp.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-315) · [LMX adapter: document.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1708)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_2240241f04c0eaf3).

  <a id="reading-method-capi_2240241f04c0eaf3"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\mpack_expect_array`](../../docs/core_catalog/bindings/document.lm2#L6362)

  Считывает начало array, возвращая количество его элементов.

  **Форма вызова [`mpack_expect_array`](../../docs/core_catalog/bindings/document.lm2#L6362):**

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

  Источник: [mpack-expect.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-758) · [LMX adapter: document.lm2:6356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6356) · [mpack-expect.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-773) · [LMX adapter: document.lm2:6356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6356)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_9f6760b4349cb649).

  <a id="reading-method-capi_9f6760b4349cb649"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document\binary\mpack_expect_array_alloc_impl`](../../docs/core_catalog/bindings/document.lm2#L4551)

  **Форма вызова [`mpack_expect_array_alloc_impl`](../../docs/core_catalog/bindings/document.lm2#L4551):**

  ```lm2
  document\binary\mpack\mpack_expect_array_alloc_impl(input_reader input_element_size input_max_count input_out_count input_allow_nil)
  ```

  **Реализация C:** [mpack-expect.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-454)

  Источник: [mpack-expect.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-912) · [LMX adapter: document.lm2:4537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4537) · [mpack-expect.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-914) · [LMX adapter: document.lm2:4537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4537)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7ef73a778685a783).

  <a id="reading-method-capi_7ef73a778685a783"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document\binary\mpack_expect_array_match`](../../docs/core_catalog/bindings/document.lm2#L4603)

  Считывает начало array заданного точного размера.

  **Форма вызова [`mpack_expect_array_match`](../../docs/core_catalog/bindings/document.lm2#L4603):**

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

  Источник: [mpack-expect.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-805) · [LMX adapter: document.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4596) · [mpack-expect.h:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-814) · [LMX adapter: document.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4596)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d2dfe3f11d0f4cc4).

  <a id="reading-method-capi_d2dfe3f11d0f4cc4"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document\binary\mpack_expect_array_max`](../../docs/core_catalog/bindings/document.lm2#L4637)

  Считывает начало array с числом элементов не более `max_count`, возвращая количество его элементов.

  **Форма вызова [`mpack_expect_array_max`](../../docs/core_catalog/bindings/document.lm2#L4637):**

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

  **Реализация в заголовке:** [mpack-expect.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-801) · [LMX adapter: document.lm2:4629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4629)

  Источник: [mpack-expect.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-789) · [LMX adapter: document.lm2:4629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4629) · [mpack-expect.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-801) · [LMX adapter: document.lm2:4629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4629)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_6da1293e72cb83a7).

  <a id="reading-method-capi_6da1293e72cb83a7"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document\binary\mpack_expect_array_max_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4696)

  Считывает нулевой узел или начало array с числом элементов не более max_count, возвращает информацию о том, был ли array прочитан, и подсчитывает количество пар ключ/значение.

  **Результат:** `true`, если array прочитан успешно; `false`, если было прочитано ноль или произошла ошибка.

  **Форма вызова [`mpack_expect_array_max_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4696):**

  ```lm2
  document\binary\mpack\mpack_expect_array_max_or_nil(input_reader input_max_count input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если array был прочитан, за ним следует количество значений, равное количеству элементов array. `mpack_done_array`() также следует вызывать после прочтения всех элементов (только если был прочитан array).

  mpack_error_type, если значение не равно нулю или array.

  </details>

  **Реализация C:** [mpack-expect.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-441)

  Источник: [mpack-expect.h:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-839) · [LMX adapter: document.lm2:4683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4683) · [mpack-expect.h:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-852) · [LMX adapter: document.lm2:4683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4683)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_fb47e23f4183e06d).

  <a id="reading-method-capi_fb47e23f4183e06d"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document\binary\mpack_expect_array_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4363)

  Считывает нулевой узел или начало array, возвращает информацию о том, был ли array прочитан, и подсчитывает количество его элементов.

  **Результат:** `true`, если array прочитан успешно; `false`, если было прочитано ноль или произошла ошибка.

  **Форма вызова [`mpack_expect_array_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4363):**

  ```lm2
  document\binary\mpack\mpack_expect_array_or_nil(input_reader input_count)
  ```

  <a id="worked-capi_1e82a50ef8dea3e4"></a>
  **Пример на LMX · `mpack_expect_array_or_nil`**

  Сохраним ответ `mpack_expect_array_or_nil` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document\binary\mpack\mpack_expect_array_or_nil(reader count)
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

  Источник: [mpack-expect.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-816) · [LMX adapter: document.lm2:4352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4352) · [mpack-expect.h:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-837) · [LMX adapter: document.lm2:4352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4352)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_1e82a50ef8dea3e4).

  <a id="reading-method-capi_1e82a50ef8dea3e4"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document\binary\mpack_expect_array_range`](../../docs/core_catalog/bindings/document.lm2#L4721)

  Считывает начало array с количеством элементов в заданном диапазоне, возвращая количество элементов.

  **Форма вызова [`mpack_expect_array_range`](../../docs/core_catalog/bindings/document.lm2#L4721):**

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

  Источник: [mpack-expect.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-775) · [LMX adapter: document.lm2:4712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4712) · [mpack-expect.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-787) · [LMX adapter: document.lm2:4712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4712)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_5c3868ed453f38fb).

  <a id="reading-method-capi_5c3868ed453f38fb"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

### Числа и логические значения

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `ctx`, `reader`, `pUInBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `result`, `value`, `pnValue`, `puValue`, `pItem`, `pValue`, `pdValue`, `pbBool` | Места для прочитанного элемента или типизированного результата. QCBOR заполняет их при успешном чтении; состояние ошибки хранится в его контексте. |
| `pMantissa`, `MantissaBuffer` | Диапазон байтов/текста, вложенный CBOR или место для мантиссы. Представления диапазонов содержат адрес и длину; отдельный MantissaBuffer предоставляет память для результата. |
| `uConvertTypes`, `uTagRequirement`, `min_value`, `max_value` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `dest` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |

- [`document\binary\QCBORDecode_GetBigFloat`](../../docs/core_catalog/bindings/document.lm2#L11101)

  Раскодируйте следующий элемент как большой float.

  **Форма вызова [`QCBORDecode_GetBigFloat`](../../docs/core_catalog/bindings/document.lm2#L11101):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloat(input_pCtx input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  **Реализация C:** [qcbor_decode.c:7191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7191)

  Источник: [qcbor_spiffy_decode.h:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1612) · [LMX adapter: document.lm2:11084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11084) · [qcbor_spiffy_decode.h:1640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1640) · [LMX adapter: document.lm2:11084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11084)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c235b44fb7f0aa02).

  <a id="reading-method-capi_c235b44fb7f0aa02"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetBigFloatBig`](../../docs/core_catalog/bindings/document.lm2#L10812)

  Декодируйте следующий элемент как большой float с большой мантиссой.

  **Форма вызова [`QCBORDecode_GetBigFloatBig`](../../docs/core_catalog/bindings/document.lm2#L10812):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatBig(input_pCtx input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_TYPE_BIGFLOAT и QCBORDecode_GetBigFloat().

  </details>

  **Реализация C:** [qcbor_decode.c:7277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7277)

  Источник: [qcbor_spiffy_decode.h:1660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1660) · [LMX adapter: document.lm2:10793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10793) · [qcbor_spiffy_decode.h:1686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1686) · [LMX adapter: document.lm2:10793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10793)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_649f8d0f0917d253).

  <a id="reading-method-capi_649f8d0f0917d253"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetBignum`](../../docs/core_catalog/bindings/document.lm2#L11038)

  Декодируйте следующий элемент как большое число.

  **Форма вызова [`QCBORDecode_GetBignum`](../../docs/core_catalog/bindings/document.lm2#L11038):**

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

  Источник: [qcbor_spiffy_decode.h:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1402) · [LMX adapter: document.lm2:11026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11026) · [qcbor_spiffy_decode.h:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1451) · [LMX adapter: document.lm2:11026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11026)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3aed8a430d485ca3).

  <a id="reading-method-capi_3aed8a430d485ca3"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetBool`](../../docs/core_catalog/bindings/document.lm2#L10600)

  Декодируйте следующий элемент как boolean значение.

  **Форма вызова [`QCBORDecode_GetBool`](../../docs/core_catalog/bindings/document.lm2#L10600):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBool(input_pCtx input_pbBool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:4567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4567)

  Источник: [qcbor_decode.c:4563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4563) · [qcbor_spiffy_decode.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1127) · [LMX adapter: document.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10591)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_27686f8d5cf74f40).

  <a id="reading-method-capi_27686f8d5cf74f40"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L11117)

  Расшифруйте следующий элемент как десятичную дробь.

  **Форма вызова [`QCBORDecode_GetDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L11117):**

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

  Источник: [qcbor_spiffy_decode.h:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1474) · [LMX adapter: document.lm2:11084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11084) · [qcbor_spiffy_decode.h:1521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1521) · [LMX adapter: document.lm2:11084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11084)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1cd7f8e99f6b4afb).

  <a id="reading-method-capi_1cd7f8e99f6b4afb"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetDecimalFractionBig`](../../docs/core_catalog/bindings/document.lm2#L10836)

  Декодируйте следующий элемент как десятичную дробь с большой мантиссой.

  **Форма вызова [`QCBORDecode_GetDecimalFractionBig`](../../docs/core_catalog/bindings/document.lm2#L10836):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionBig(input_pCtx input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  **Реализация C:** [qcbor_decode.c:7092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7092)

  Источник: [qcbor_spiffy_decode.h:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1541) · [LMX adapter: document.lm2:10793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10793) · [qcbor_spiffy_decode.h:1586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1586) · [LMX adapter: document.lm2:10793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10793)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_674286e72af02209).

  <a id="reading-method-capi_674286e72af02209"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L10572)

  Декодируйте следующий элемент в значение с плавающей запятой double.

  **Форма вызова [`QCBORDecode_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L10572):**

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

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2494) · [LMX adapter: document.lm2:10564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10564)

  Источник: [qcbor_spiffy_decode.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-521) · [LMX adapter: document.lm2:10564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10564) · [qcbor_spiffy_decode.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-543) · [LMX adapter: document.lm2:10564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10564)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e27c798bae766011).

  <a id="reading-method-capi_e27c798bae766011"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L10664)

  Декодируйте следующий элемент в число с плавающей запятой double с помощью базового преобразования.

  **Форма вызова [`QCBORDecode_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L10664):**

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

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2457) · [LMX adapter: document.lm2:10654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10654)

  Источник: [qcbor_spiffy_decode.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-557) · [LMX adapter: document.lm2:10654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10654) · [qcbor_spiffy_decode.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-589) · [LMX adapter: document.lm2:10654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10654)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2722a07809cd7d6a).

  <a id="reading-method-capi_2722a07809cd7d6a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetDoubleConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10674)

  Декодируйте следующий элемент как значение с плавающей запятой double с преобразованием.

  **Форма вызова [`QCBORDecode_GetDoubleConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10674):**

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

  Источник: [qcbor_spiffy_decode.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-606) · [LMX adapter: document.lm2:10654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10654) · [qcbor_spiffy_decode.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-630) · [LMX adapter: document.lm2:10654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10654)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_fbc597a058dd8249).

  <a id="reading-method-capi_fbc597a058dd8249"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetInt64`](../../docs/core_catalog/bindings/document.lm2#L10586)

  Декодируйте следующий элемент в signed integer 64.

  **Форма вызова [`QCBORDecode_GetInt64`](../../docs/core_catalog/bindings/document.lm2#L10586):**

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

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2424) · [LMX adapter: document.lm2:10577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10577)

  Источник: [qcbor_spiffy_decode.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-209) · [LMX adapter: document.lm2:10577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10577) · [qcbor_spiffy_decode.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-231) · [LMX adapter: document.lm2:10577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10577)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9d8eceb67b66215c).

  <a id="reading-method-capi_9d8eceb67b66215c"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10704)

  Декодируйте следующий элемент в integer со знаком 64 с помощью базовых преобразований.

  **Форма вызова [`QCBORDecode_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10704):**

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

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2387) · [LMX adapter: document.lm2:10695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10695)

  Источник: [qcbor_spiffy_decode.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-245) · [LMX adapter: document.lm2:10695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10695) · [qcbor_spiffy_decode.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-283) · [LMX adapter: document.lm2:10695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10695)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_970e70b4591166b4).

  <a id="reading-method-capi_970e70b4591166b4"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10715)

  Декодируйте следующий элемент в signed integer 64 с преобразованиями.

  **Форма вызова [`QCBORDecode_GetInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10715):**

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

  Источник: [qcbor_spiffy_decode.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-300) · [LMX adapter: document.lm2:10695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10695) · [qcbor_spiffy_decode.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-338) · [LMX adapter: document.lm2:10695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10695)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ff1b8edb11b428be).

  <a id="reading-method-capi_ff1b8edb11b428be"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetUInt64`](../../docs/core_catalog/bindings/document.lm2#L10634)

  Декодируйте следующий элемент в unsigned integer 64.

  **Форма вызова [`QCBORDecode_GetUInt64`](../../docs/core_catalog/bindings/document.lm2#L10634):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64(input_pCtx input_puValue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ERR_NUMBER_SIGN_CONVERSION устанавливается, если входное значение представляет собой отрицательное integer.

  См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

  См. также QCBORDecode_GetUInt64Convert() и QCBORDecode_GetUInt64ConvertAll().

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2222) · [LMX adapter: document.lm2:10626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10626)

  Источник: [qcbor_spiffy_decode.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-355) · [LMX adapter: document.lm2:10626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10626) · [qcbor_spiffy_decode.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-371) · [LMX adapter: document.lm2:10626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10626)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_51538dae0c49d0db).

  <a id="reading-method-capi_51538dae0c49d0db"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10748)

  Декодируйте следующий элемент как unsigned 64-битное integer с помощью базовых преобразований.

  **Форма вызова [`QCBORDecode_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10748):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64Convert(input_pCtx input_uConvertTypes input_puValue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ERR_HW_FLOAT_DISABLED, если встречается число single precision. Если поддержка половинной точности отключена, при обнаружении числа половинной точности будет установлен QCBOR_ERR_HALF_PRECISION_DISABLED.

  Если использование чисел с плавающей запятой отключено, при обнаружении значения с плавающей запятой будет установлен QCBOR_ERR_ALL_FLOAT_DISABLED.

  См. также QCBORDecode_GetUInt64Convert() и QCBORDecode_GetUInt64ConvertAll().

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2185) · [LMX adapter: document.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10736)

  Источник: [qcbor_spiffy_decode.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-385) · [LMX adapter: document.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10736) · [qcbor_spiffy_decode.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-410) · [LMX adapter: document.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10736)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_801c46144f508163).

  <a id="reading-method-capi_801c46144f508163"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetUInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10759)

  Декодировать следующий элемент в unsigned 64-битное integer с преобразованиями.

  **Форма вызова [`QCBORDecode_GetUInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10759):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertAll(input_pCtx input_uConvertTypes input_puValue)
  ```

  **Реализация C:** [qcbor_decode.c:6195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6195)

  Источник: [qcbor_spiffy_decode.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-427) · [LMX adapter: document.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10736) · [qcbor_spiffy_decode.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-441) · [LMX adapter: document.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10736)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ec2820adcacffe4e).

  <a id="reading-method-capi_ec2820adcacffe4e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_Private_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L10690)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L10690):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetDoubleConvert(input_pCtx input_uConvertTypes input_pValue input_pItem)
  ```

  **Реализация C:** [qcbor_decode.c:6376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6376)

  Источник: [qcbor_spiffy_decode.h:2105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2105) · [LMX adapter: document.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10679) · [qcbor_spiffy_decode.h:2107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2107) · [LMX adapter: document.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10679)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5664cafa407a243a).

  <a id="reading-method-capi_5664cafa407a243a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\QCBORDecode_Private_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10731)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10731):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetInt64Convert(input_pCtx input_uConvertTypes input_pnValue input_pItem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Почти общедоступный method декодирования числа и преобразования в int64_t (получастный).

  </details>

  **Реализация C:** [qcbor_decode.c:5590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5590)

  Источник: [qcbor_decode.c:5579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5579) · [qcbor_spiffy_decode.h:2080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2080) · [LMX adapter: document.lm2:10720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10720)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0522e8e7ca85bde7).

  <a id="reading-method-capi_0522e8e7ca85bde7"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_Private_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10776)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10776):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetUInt64Convert(input_pCtx input_uConvertTypes input_puValue input_pItem)
  ```

  **Реализация C:** [qcbor_decode.c:6000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6000)

  Источник: [qcbor_spiffy_decode.h:2043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2043) · [LMX adapter: document.lm2:10764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10764) · [qcbor_spiffy_decode.h:2045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2045) · [LMX adapter: document.lm2:10764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10764)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ae754ec887b38f9d).

  <a id="reading-method-capi_ae754ec887b38f9d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBOR_Int64ToInt16`](../../docs/core_catalog/bindings/document.lm2#L9006)

  **Форма вызова [`QCBOR_Int64ToInt16`](../../docs/core_catalog/bindings/document.lm2#L9006):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToInt16(input_src input_dest)
  ```

  **Реализация в заголовке:** [qcbor_decode.h:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1431) · [LMX adapter: document.lm2:8998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8998)

  Источник: [qcbor_decode.h:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1431) · [LMX adapter: document.lm2:8998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8998)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_184149f1790c3fd9).

  <a id="reading-method-capi_184149f1790c3fd9"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBOR_Int64ToInt32`](../../docs/core_catalog/bindings/document.lm2#L9021)

  Безопасно преобразуйте int64_t в меньшие integer.

  **Результат:** 0 в случае успеха -1 в противном случае

  При декодировании integer декодер CBOR вернет значение как int64_t, если только integer не находится в диапазоне `INT64_MAX` и

  **Форма вызова [`QCBOR_Int64ToInt32`](../../docs/core_catalog/bindings/document.lm2#L9021):**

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

  **Реализация в заголовке:** [qcbor_decode.h:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1420) · [LMX adapter: document.lm2:9011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9011)

  Источник: [qcbor_decode.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1376) · [LMX adapter: document.lm2:9011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9011) · [qcbor_decode.h:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1420) · [LMX adapter: document.lm2:9011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9011)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_546e7d5689646c22).

  <a id="reading-method-capi_546e7d5689646c22"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBOR_Int64ToInt8`](../../docs/core_catalog/bindings/document.lm2#L9034)

  **Форма вызова [`QCBOR_Int64ToInt8`](../../docs/core_catalog/bindings/document.lm2#L9034):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToInt8(input_src input_dest)
  ```

  **Реализация в заголовке:** [qcbor_decode.h:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1442) · [LMX adapter: document.lm2:9026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9026)

  Источник: [qcbor_decode.h:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1442) · [LMX adapter: document.lm2:9026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9026)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_845ac6e0e0f25127).

  <a id="reading-method-capi_845ac6e0e0f25127"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBOR_Int64ToUInt16`](../../docs/core_catalog/bindings/document.lm2#L9048)

  https://github.com/laurencelundblade/QCBOR/pull/243 Для обратной совместимости

  **Форма вызова [`QCBOR_Int64ToUInt16`](../../docs/core_catalog/bindings/document.lm2#L9048):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToUInt16(input_src input_dest)
  ```

  **Реализация в заголовке:** [qcbor_decode.h:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1470) · [LMX adapter: document.lm2:9039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9039)

  Источник: [qcbor_decode.h:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1463) · [LMX adapter: document.lm2:9039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9039) · [qcbor_decode.h:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1470) · [LMX adapter: document.lm2:9039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9039)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_234fe67188b9f63a).

  <a id="reading-method-capi_234fe67188b9f63a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBOR_Int64ToUInt32`](../../docs/core_catalog/bindings/document.lm2#L9061)

  **Форма вызова [`QCBOR_Int64ToUInt32`](../../docs/core_catalog/bindings/document.lm2#L9061):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToUInt32(input_src input_dest)
  ```

  **Реализация в заголовке:** [qcbor_decode.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1453) · [LMX adapter: document.lm2:9053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9053)

  Источник: [qcbor_decode.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1453) · [LMX adapter: document.lm2:9053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9053)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_52eb45f95e93d967).

  <a id="reading-method-capi_52eb45f95e93d967"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBOR_Int64ToUInt64`](../../docs/core_catalog/bindings/document.lm2#L9074)

  **Форма вызова [`QCBOR_Int64ToUInt64`](../../docs/core_catalog/bindings/document.lm2#L9074):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToUInt64(input_src input_dest)
  ```

  **Реализация в заголовке:** [qcbor_decode.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1492) · [LMX adapter: document.lm2:9066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9066)

  Источник: [qcbor_decode.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1492) · [LMX adapter: document.lm2:9066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9066)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ba828d1b854b3473).

  <a id="reading-method-capi_ba828d1b854b3473"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBOR_Int64ToUInt8`](../../docs/core_catalog/bindings/document.lm2#L9087)

  **Форма вызова [`QCBOR_Int64ToUInt8`](../../docs/core_catalog/bindings/document.lm2#L9087):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToUInt8(input_src input_dest)
  ```

  **Реализация в заголовке:** [qcbor_decode.h:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1481) · [LMX adapter: document.lm2:9079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9079)

  Источник: [qcbor_decode.h:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1481) · [LMX adapter: document.lm2:9079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9079)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1fc93f5293e1d3a1).

  <a id="reading-method-capi_1fc93f5293e1d3a1"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\UsefulInputBuf_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L14217)

  Получите double из input buffer.

  **Результат:** double.

  См. UsefulInputBuf_GetByte(). Это работает так же, за исключением того, что возвращает double и потребляется восемь byte.

  Входные byte интерпретируются в сетевом порядке (с обратным порядком byte).

  **Форма вызова [`UsefulInputBuf_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L14217):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetDouble(input_pUInBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2535) · [LMX adapter: document.lm2:14209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14209)

  Источник: [UsefulBuf.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1681) · [LMX adapter: document.lm2:14209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14209) · [UsefulBuf.h:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1693) · [LMX adapter: document.lm2:14209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14209)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_504386a0c9c591cd).

  <a id="reading-method-capi_504386a0c9c591cd"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\UsefulInputBuf_GetFloat`](../../docs/core_catalog/bindings/document.lm2#L14229)

  Получите float из input buffer.

  **Результат:** float.

  См. UsefulInputBuf_GetByte(). Это работает так же, за исключением того, что возвращается float и используются четыре byte.

  Входные byte интерпретируются в сетевом порядке (с обратным порядком byte).

  **Форма вызова [`UsefulInputBuf_GetFloat`](../../docs/core_catalog/bindings/document.lm2#L14229):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetFloat(input_pUInBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2527) · [LMX adapter: document.lm2:14221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14221)

  Источник: [UsefulBuf.h:1666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1666) · [LMX adapter: document.lm2:14221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14221) · [UsefulBuf.h:1678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1678) · [LMX adapter: document.lm2:14221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14221)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1317c3095427c1ab).

  <a id="reading-method-capi_1317c3095427c1ab"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\UsefulInputBuf_GetUint16`](../../docs/core_catalog/bindings/document.lm2#L14285)

  Получите `uint16_t` из input buffer.

  **Результат:** `uint16_t.`

  См. UsefulInputBuf_GetByte(). Это работает так же, за исключением того, что возвращается `uint16_t` и используются два byte.

  Входные byte интерпретируются в сетевом порядке (с обратным порядком byte).

  **Форма вызова [`UsefulInputBuf_GetUint16`](../../docs/core_catalog/bindings/document.lm2#L14285):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetUint16(input_pUInBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2389) · [LMX adapter: document.lm2:14277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14277)

  Источник: [UsefulBuf.h:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1620) · [LMX adapter: document.lm2:14277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14277) · [UsefulBuf.h:1632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1632) · [LMX adapter: document.lm2:14277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14277)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_eb0e3dc508d72e21).

  <a id="reading-method-capi_eb0e3dc508d72e21"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\UsefulInputBuf_GetUint32`](../../docs/core_catalog/bindings/document.lm2#L14297)

  Получите `uint32_t` из input buffer.

  **Результат:** `uint32_t.`

  См. UsefulInputBuf_GetByte(). Это работает так же, за исключением того, что возвращается `uint32_t` и используются четыре byte.

  Входные byte интерпретируются в сетевом порядке (с обратным порядком byte).

  **Форма вызова [`UsefulInputBuf_GetUint32`](../../docs/core_catalog/bindings/document.lm2#L14297):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetUint32(input_pUInBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2427) · [LMX adapter: document.lm2:14289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14289)

  Источник: [UsefulBuf.h:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1635) · [LMX adapter: document.lm2:14289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14289) · [UsefulBuf.h:1647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1647) · [LMX adapter: document.lm2:14289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14289)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d9ba3a0ce6356a5c).

  <a id="reading-method-capi_d9ba3a0ce6356a5c"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\UsefulInputBuf_GetUint64`](../../docs/core_catalog/bindings/document.lm2#L14309)

  Получите `uint64_t` из input buffer.

  **Результат:** uint64_t.

  См. UsefulInputBuf_GetByte(). Это работает так же, за исключением того, что возвращает `uint64_t` и потребляется восемь byte.

  Входные byte интерпретируются в сетевом порядке (с обратным порядком byte).

  **Форма вызова [`UsefulInputBuf_GetUint64`](../../docs/core_catalog/bindings/document.lm2#L14309):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetUint64(input_pUInBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2460) · [LMX adapter: document.lm2:14301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14301)

  Источник: [UsefulBuf.h:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1650) · [LMX adapter: document.lm2:14301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14301) · [UsefulBuf.h:1662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1662) · [LMX adapter: document.lm2:14301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14301)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2df488b78cacc601).

  <a id="reading-method-capi_2df488b78cacc601"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cbor_value_get_boolean`](../../docs/core_catalog/bindings/document.lm2#L15980)

  **Форма вызова [`cbor_value_get_boolean`](../../docs/core_catalog/bindings/document.lm2#L15980):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_boolean(input_value input_result)
  ```

  **Реализация в заголовке:** [cbor.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-393) · [LMX adapter: document.lm2:15973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15973)

  Источник: [cbor.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-393) · [LMX adapter: document.lm2:15973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15973)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_a607f29694608a30).

  <a id="reading-method-capi_a607f29694608a30"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cbor_value_get_double`](../../docs/core_catalog/bindings/document.lm2#L15904)

  **Форма вызова [`cbor_value_get_double`](../../docs/core_catalog/bindings/document.lm2#L15904):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_double(input_value input_result)
  ```

  **Реализация в заголовке:** [cbor.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-626) · [LMX adapter: document.lm2:15897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15897)

  Источник: [cbor.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-626) · [LMX adapter: document.lm2:15897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15897)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_f4720e281781dbf1).

  <a id="reading-method-capi_f4720e281781dbf1"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\cbor_value_get_float`](../../docs/core_catalog/bindings/document.lm2#L15916)

  **Форма вызова [`cbor_value_get_float`](../../docs/core_catalog/bindings/document.lm2#L15916):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_float(input_value input_result)
  ```

  **Реализация в заголовке:** [cbor.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-614) · [LMX adapter: document.lm2:15909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15909)

  Источник: [cbor.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-614) · [LMX adapter: document.lm2:15909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15909)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_b567ed393663c1b9).

  <a id="reading-method-capi_b567ed393663c1b9"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\cbor_value_get_half_float`](../../docs/core_catalog/bindings/document.lm2#L15848)

  **Форма вызова [`cbor_value_get_half_float`](../../docs/core_catalog/bindings/document.lm2#L15848):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_half_float(input_value input_result)
  ```

  **Реализация в заголовке:** [cbor.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-602) · [LMX adapter: document.lm2:15841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15841)

  Источник: [cbor.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-602) · [LMX adapter: document.lm2:15841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15841)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_92141182197db987).

  <a id="reading-method-capi_92141182197db987"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\cbor_value_get_half_float_as_float`](../../docs/core_catalog/bindings/document.lm2#L15926)

  Извлекает значение CBOR с плавающей запятой половинной точности (bit 16), на которое указывает значение \a, преобразует его в float и сохраняет в `result.`. Если iterator `value` не указывает на значение с плавающей запятой половинной точности, поведение не определено, поэтому проверка с помощью \ref Рекомендуется cbor_value_get_type или `cbor_value_is_half_float`.

  **Форма вызова [`cbor_value_get_half_float_as_float`](../../docs/core_catalog/bindings/document.lm2#L15926):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_half_float_as_float(input_value input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: cbor_value_get_type(), cbor_value_is_valid(), cbor_value_is_half_float(), cbor_value_get_half_float(), cbor_value_get_float()

  </details>

  **Реализация C:** [cborparser_float.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser_float.c&lang=ru#line-40)

  Источник: [cborparser_float.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser_float.c&lang=ru#line-32) · [cbor.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-601) · [LMX adapter: document.lm2:15909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15909)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_05129816d65d6dbc).

  <a id="reading-method-capi_05129816d65d6dbc"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\cbor_value_get_int`](../../docs/core_catalog/bindings/document.lm2#L15938)

  **Форма вызова [`cbor_value_get_int`](../../docs/core_catalog/bindings/document.lm2#L15938):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_int(input_value input_result)
  ```

  **Реализация в заголовке:** [cbor.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-441) · [LMX adapter: document.lm2:15931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15931)

  Источник: [cbor.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-441) · [LMX adapter: document.lm2:15931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15931)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_0b05eaa3e1907afb).

  <a id="reading-method-capi_0b05eaa3e1907afb"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cbor_value_get_int64`](../../docs/core_catalog/bindings/document.lm2#L15959)

  **Форма вызова [`cbor_value_get_int64`](../../docs/core_catalog/bindings/document.lm2#L15959):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_int64(input_value input_result)
  ```

  **Реализация в заголовке:** [cbor.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-432) · [LMX adapter: document.lm2:15952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15952)

  Источник: [cbor.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-432) · [LMX adapter: document.lm2:15952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15952)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_2094ede705034a7d).

  <a id="reading-method-capi_2094ede705034a7d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cbor_value_get_int64_checked`](../../docs/core_catalog/bindings/document.lm2#L15968)

  Извлекает integer значение CBOR, на которое указывает `value`, и сохраняет его в \a result. Если iterator `value` не указывает на integer значение, поведение не определено, поэтому рекомендуется проверить с помощью `cbor_value_get_type` или cbor_value_is_integer.

  **Форма вызова [`cbor_value_get_int64_checked`](../../docs/core_catalog/bindings/document.lm2#L15968):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_int64_checked(input_value input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В отличие от `cbor_value_get_int64`(), эта function проверяет, помещается ли сохраненное integer в `result` без потери данных. Если число находится за пределами допустимого диапазона для datatype, эта function возвращает исправимую ошибку CborErrorDataTooLarge. В этом случае используйте либо cbor_value_get_uint64() (если число положительное), либо cbor_value_get_raw_integer().

  са: cbor_value_get_type(), cbor_value_is_valid(), cbor_value_is_integer(), cbor_value_get_int64()

  </details>

  **Реализация C:** [cborparser.c:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-803)

  Источник: [cborparser.c:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-788) · [cbor.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-450) · [LMX adapter: document.lm2:15952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15952)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_0a8987391e21c175).

  <a id="reading-method-capi_0a8987391e21c175"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cbor_value_get_int_checked`](../../docs/core_catalog/bindings/document.lm2#L15947)

  Извлекает integer значение CBOR, на которое указывает `value`, и сохраняет его в \a result. Если iterator `value` не указывает на integer значение, поведение не определено, поэтому рекомендуется проверить с помощью `cbor_value_get_type` или cbor_value_is_integer.

  **Форма вызова [`cbor_value_get_int_checked`](../../docs/core_catalog/bindings/document.lm2#L15947):**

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

  Источник: [cborparser.c:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-828) · [cbor.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-451) · [LMX adapter: document.lm2:15931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15931)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_15184935148ab459).

  <a id="reading-method-capi_15184935148ab459"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cbor_value_get_raw_integer`](../../docs/core_catalog/bindings/document.lm2#L16068)

  **Форма вызова [`cbor_value_get_raw_integer`](../../docs/core_catalog/bindings/document.lm2#L16068):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_raw_integer(input_value input_result)
  ```

  **Реализация в заголовке:** [cbor.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-418) · [LMX adapter: document.lm2:16061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16061)

  Источник: [cbor.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-418) · [LMX adapter: document.lm2:16061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16061)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_70abbdab3e416886).

  <a id="reading-method-capi_70abbdab3e416886"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cbor_value_get_uint64`](../../docs/core_catalog/bindings/document.lm2#L16074)

  **Форма вызова [`cbor_value_get_uint64`](../../docs/core_catalog/bindings/document.lm2#L16074):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_uint64(input_value input_result)
  ```

  **Реализация в заголовке:** [cbor.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-425) · [LMX adapter: document.lm2:16061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16061)

  Источник: [cbor.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-425) · [LMX adapter: document.lm2:16061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16061)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_466b0b88fb304026).

  <a id="reading-method-capi_466b0b88fb304026"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_bool`](../../docs/core_catalog/bindings/document.lm2#L1658)

  Считывает boolean значение из бэкэнда

  **Форма вызова [`cmp_read_bool`](../../docs/core_catalog/bindings/document.lm2#L1658):**

  ```lm2
  document\binary\cmp\cmp_read_bool(input_ctx input_b)
  ```

  **Реализация C:** [cmp.c:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2298)

  Источник: [cmp.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-287) · [LMX adapter: document.lm2:1649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1649) · [cmp.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-288) · [LMX adapter: document.lm2:1649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1649)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_84d40b2abdd0f6e5).

  <a id="reading-method-capi_84d40b2abdd0f6e5"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_bool_as_u8`](../../docs/core_catalog/bindings/document.lm2#L1793)

  Считывает boolean значение как unsigned char из серверной части; это полезно, если ваше приложение использует другой boolean type.

  **Форма вызова [`cmp_read_bool_as_u8`](../../docs/core_catalog/bindings/document.lm2#L1793):**

  ```lm2
  document\binary\cmp\cmp_read_bool_as_u8(input_ctx input_b)
  ```

  **Реализация C:** [cmp.c:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2317)

  Источник: [cmp.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-290) · [LMX adapter: document.lm2:1783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1783) · [cmp.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-294) · [LMX adapter: document.lm2:1783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1783)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_83de7996539440de).

  <a id="reading-method-capi_83de7996539440de"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_decimal`](../../docs/core_catalog/bindings/document.lm2#L1296)

  Считывает значение с плавающей запятой (одинарной или с точностью double) из серверной части.

  **Форма вызова [`cmp_read_decimal`](../../docs/core_catalog/bindings/document.lm2#L1296):**

  ```lm2
  document\binary\cmp\cmp_read_decimal(input_ctx input_d)
  ```

  **Реализация C:** [cmp.c:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2265)

  Источник: [cmp.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-276) · [LMX adapter: document.lm2:1287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1287) · [cmp.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-281) · [LMX adapter: document.lm2:1287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1287)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_cd203e526f8457d0).

  <a id="reading-method-capi_cd203e526f8457d0"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_double`](../../docs/core_catalog/bindings/document.lm2#L1303)

  **Форма вызова [`cmp_read_double`](../../docs/core_catalog/bindings/document.lm2#L1303):**

  ```lm2
  document\binary\cmp\cmp_read_double(input_ctx input_d)
  ```

  **Реализация C:** [cmp.c:2249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2249)

  Источник: [cmp.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-484) · [LMX adapter: document.lm2:1287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1287)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_3d74fceccddab0d3).

  <a id="reading-method-capi_3d74fceccddab0d3"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\cmp_read_float`](../../docs/core_catalog/bindings/document.lm2#L1316)

  **Форма вызова [`cmp_read_float`](../../docs/core_catalog/bindings/document.lm2#L1316):**

  ```lm2
  document\binary\cmp\cmp_read_float(input_ctx input_f)
  ```

  **Реализация C:** [cmp.c:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2233)

  Источник: [cmp.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-483) · [LMX adapter: document.lm2:1308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1308)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_91e58b5bb6d7beff).

  <a id="reading-method-capi_91e58b5bb6d7beff"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\cmp_read_int`](../../docs/core_catalog/bindings/document.lm2#L1354)

  Считывает integer со знаком, которое помещается в число int со знаком.

  **Форма вызова [`cmp_read_int`](../../docs/core_catalog/bindings/document.lm2#L1354):**

  ```lm2
  document\binary\cmp\cmp_read_int(input_ctx input_i)
  ```

  **Реализация C:** [cmp.c:1920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1920)

  Источник: [cmp.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-252) · [LMX adapter: document.lm2:1344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1344) · [cmp.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-253) · [LMX adapter: document.lm2:1344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1344)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_3514fd0c28e1008c).

  <a id="reading-method-capi_3514fd0c28e1008c"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_integer`](../../docs/core_catalog/bindings/document.lm2#L1377)

  Читает integer со знаком

  **Форма вызова [`cmp_read_integer`](../../docs/core_catalog/bindings/document.lm2#L1377):**

  ```lm2
  document\binary\cmp\cmp_read_integer(input_ctx input_d)
  ```

  **Реализация C:** [cmp.c:2002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2002)

  Источник: [cmp.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-258) · [LMX adapter: document.lm2:1367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1367) · [cmp.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-259) · [LMX adapter: document.lm2:1367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1367)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_1b54c8c3fd10a8d6).

  <a id="reading-method-capi_1b54c8c3fd10a8d6"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_s16`](../../docs/core_catalog/bindings/document.lm2#L1330)

  **Форма вызова [`cmp_read_s16`](../../docs/core_catalog/bindings/document.lm2#L1330):**

  ```lm2
  document\binary\cmp\cmp_read_s16(input_ctx input_s)
  ```

  **Реализация C:** [cmp.c:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1817)

  Источник: [cmp.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-472) · [LMX adapter: document.lm2:1321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1321)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_27a175e70d4ebdf1).

  <a id="reading-method-capi_27a175e70d4ebdf1"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_s32`](../../docs/core_catalog/bindings/document.lm2#L1362)

  **Форма вызова [`cmp_read_s32`](../../docs/core_catalog/bindings/document.lm2#L1362):**

  ```lm2
  document\binary\cmp\cmp_read_s32(input_ctx input_i)
  ```

  **Реализация C:** [cmp.c:1832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1832)

  Источник: [cmp.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-473) · [LMX adapter: document.lm2:1344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1344)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_cbc8f9742152c0c4).

  <a id="reading-method-capi_cbc8f9742152c0c4"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_s64`](../../docs/core_catalog/bindings/document.lm2#L1399)

  **Форма вызова [`cmp_read_s64`](../../docs/core_catalog/bindings/document.lm2#L1399):**

  ```lm2
  document\binary\cmp\cmp_read_s64(input_ctx input_l)
  ```

  **Реализация C:** [cmp.c:1847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1847)

  Источник: [cmp.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-474) · [LMX adapter: document.lm2:1390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1390)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_0d3ffc3d55f93dea).

  <a id="reading-method-capi_0d3ffc3d55f93dea"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_s8`](../../docs/core_catalog/bindings/document.lm2#L1430)

  **Форма вызова [`cmp_read_s8`](../../docs/core_catalog/bindings/document.lm2#L1430):**

  ```lm2
  document\binary\cmp\cmp_read_s8(input_ctx input_c)
  ```

  **Реализация C:** [cmp.c:1802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1802)

  Источник: [cmp.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-471) · [LMX adapter: document.lm2:1404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1404)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_0b04e0e93a8b6347).

  <a id="reading-method-capi_0b04e0e93a8b6347"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_u16`](../../docs/core_catalog/bindings/document.lm2#L1672)

  **Форма вызова [`cmp_read_u16`](../../docs/core_catalog/bindings/document.lm2#L1672):**

  ```lm2
  document\binary\cmp\cmp_read_u16(input_ctx input_s)
  ```

  **Реализация C:** [cmp.c:2025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2025)

  Источник: [cmp.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-478) · [LMX adapter: document.lm2:1663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1663)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_1b61211407a14d2e).

  <a id="reading-method-capi_1b61211407a14d2e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_u32`](../../docs/core_catalog/bindings/document.lm2#L1695)

  **Форма вызова [`cmp_read_u32`](../../docs/core_catalog/bindings/document.lm2#L1695):**

  ```lm2
  document\binary\cmp\cmp_read_u32(input_ctx input_i)
  ```

  **Реализация C:** [cmp.c:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2040)

  Источник: [cmp.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-479) · [LMX adapter: document.lm2:1686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1686)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_1445d21b573fe3c2).

  <a id="reading-method-capi_1445d21b573fe3c2"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_u64`](../../docs/core_catalog/bindings/document.lm2#L1755)

  **Форма вызова [`cmp_read_u64`](../../docs/core_catalog/bindings/document.lm2#L1755):**

  ```lm2
  document\binary\cmp\cmp_read_u64(input_ctx input_l)
  ```

  **Реализация C:** [cmp.c:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2055)

  Источник: [cmp.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-480) · [LMX adapter: document.lm2:1746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1746)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_f8486ef0446b8ffb).

  <a id="reading-method-capi_f8486ef0446b8ffb"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_u8`](../../docs/core_catalog/bindings/document.lm2#L1814)

  **Форма вызова [`cmp_read_u8`](../../docs/core_catalog/bindings/document.lm2#L1814):**

  ```lm2
  document\binary\cmp\cmp_read_u8(input_ctx input_c)
  ```

  **Реализация C:** [cmp.c:2010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2010)

  Источник: [cmp.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-477) · [LMX adapter: document.lm2:1797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1797)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_40373d7d56baa04c).

  <a id="reading-method-capi_40373d7d56baa04c"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_uint`](../../docs/core_catalog/bindings/document.lm2#L1704)

  Считывает unsigned integer, которое помещается в unsigned int.

  **Форма вызова [`cmp_read_uint`](../../docs/core_catalog/bindings/document.lm2#L1704):**

  ```lm2
  document\binary\cmp\cmp_read_uint(input_ctx input_i)
  ```

  **Реализация C:** [cmp.c:2131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2131)

  Источник: [cmp.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-267) · [LMX adapter: document.lm2:1686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1686) · [cmp.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-268) · [LMX adapter: document.lm2:1686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1686)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_c2464ea62f5b12dc).

  <a id="reading-method-capi_c2464ea62f5b12dc"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_uinteger`](../../docs/core_catalog/bindings/document.lm2#L1769)

  Читает unsigned integer

  **Форма вызова [`cmp_read_uinteger`](../../docs/core_catalog/bindings/document.lm2#L1769):**

  ```lm2
  document\binary\cmp\cmp_read_uinteger(input_ctx input_u)
  ```

  **Реализация C:** [cmp.c:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2228)

  Источник: [cmp.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-273) · [LMX adapter: document.lm2:1759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1759) · [cmp.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-274) · [LMX adapter: document.lm2:1759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1759)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_2392dc9b597689fa).

  <a id="reading-method-capi_2392dc9b597689fa"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_bool`](../../docs/core_catalog/bindings/document.lm2#L6322)

  Считывает boolean значение.

  **Форма вызова [`mpack_expect_bool`](../../docs/core_catalog/bindings/document.lm2#L6322):**

  ```lm2
  document\binary\mpack\mpack_expect_bool(input_reader)
  ```

  <a id="worked-capi_f7b8a7cc8e78cdb5"></a>
  **Пример на LMX · `mpack_expect_bool`**

  Сохраним ответ `mpack_expect_bool` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document\binary\mpack\mpack_expect_bool(reader)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: integer повышают mpack_error_type; значение должно быть строго boolean.

  </details>

  **Реализация C:** [mpack-expect.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-327)

  Источник: [mpack-expect.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-580) · [LMX adapter: document.lm2:6316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6316) · [mpack-expect.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-585) · [LMX adapter: document.lm2:6316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6316)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f7b8a7cc8e78cdb5).

  <a id="reading-method-capi_f7b8a7cc8e78cdb5"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_double`](../../docs/core_catalog/bindings/document.lm2#L6178)

  Считывает число, возвращая значение в виде double. Базовое значение может быть integer float или double; значение преобразуется в double.

  **Форма вызова [`mpack_expect_double`](../../docs/core_catalog/bindings/document.lm2#L6178):**

  ```lm2
  document\binary\mpack\mpack_expect_double(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type, если базовое значение не является integer float, double or.

  Примечание. Чтение очень большого integer с помощью этой function может привести к потере точности.

  </details>

  **Реализация C:** [mpack-expect.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-202)

  Источник: [mpack-expect.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-163) · [LMX adapter: document.lm2:6171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6171) · [mpack-expect.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-172) · [LMX adapter: document.lm2:6171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6171)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_0c1f15de022dd6ca).

  <a id="reading-method-capi_0c1f15de022dd6ca"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\mpack_expect_double_range`](../../docs/core_catalog/bindings/document.lm2#L3793)

  Считывает число, проверяя, попадает ли оно в заданный диапазон, и возвращает значение в виде double. Базовое значение может быть integer float или double; значение преобразуется в double.

  **Форма вызова [`mpack_expect_double_range`](../../docs/core_catalog/bindings/document.lm2#L3793):**

  ```lm2
  document\binary\mpack\mpack_expect_double_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type, если базовое значение не является integer float, double or.

  Примечание. Чтение очень большого integer с помощью этой function может привести к потере точности.

  </details>

  **Реализация C:** [mpack-expect.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-300)

  Источник: [mpack-expect.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-475) · [LMX adapter: document.lm2:3783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3783) · [mpack-expect.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-485) · [LMX adapter: document.lm2:3783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3783)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_014fbbff67a8ec84).

  <a id="reading-method-capi_014fbbff67a8ec84"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\mpack_expect_double_strict`](../../docs/core_catalog/bindings/document.lm2#L6185)

  Читает double. Базовое значение должно быть float или double, а не integer. Это гарантирует отсутствие потери точности.

  **Форма вызова [`mpack_expect_double_strict`](../../docs/core_catalog/bindings/document.lm2#L6185):**

  ```lm2
  document\binary\mpack\mpack_expect_double_strict(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type, если базовое значение не является float или double.

  </details>

  **Реализация C:** [mpack-expect.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-228)

  Источник: [mpack-expect.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-186) · [LMX adapter: document.lm2:6171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6171) · [mpack-expect.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-192) · [LMX adapter: document.lm2:6171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6171)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_3d75b5d0d87914cc).

  <a id="reading-method-capi_3d75b5d0d87914cc"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\mpack_expect_float`](../../docs/core_catalog/bindings/document.lm2#L6196)

  Считывает число, возвращая значение в виде float. Базовое значение может быть integer float или double; значение преобразуется в float.

  **Форма вызова [`mpack_expect_float`](../../docs/core_catalog/bindings/document.lm2#L6196):**

  ```lm2
  document\binary\mpack\mpack_expect_float(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type, если базовое значение не является integer float, double or.

  Примечание. Чтение double или большого integer с помощью этой function может привести к потере точности.

  </details>

  **Реализация C:** [mpack-expect.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-179)

  Источник: [mpack-expect.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-150) · [LMX adapter: document.lm2:6189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6189) · [mpack-expect.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-159) · [LMX adapter: document.lm2:6189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6189)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_5c7c5c8dc24cefdd).

  <a id="reading-method-capi_5c7c5c8dc24cefdd"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\mpack_expect_float_range`](../../docs/core_catalog/bindings/document.lm2#L3808)

  Считывает число, проверяя, попадает ли оно в заданный диапазон, и возвращает значение в виде float. Базовое значение может быть integer float или double; значение преобразуется в float.

  **Форма вызова [`mpack_expect_float_range`](../../docs/core_catalog/bindings/document.lm2#L3808):**

  ```lm2
  document\binary\mpack\mpack_expect_float_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type, если базовое значение не является integer float, double or.

  Примечание. Чтение double или большого integer с помощью этой function может привести к потере точности.

  </details>

  **Реализация C:** [mpack-expect.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-297)

  Источник: [mpack-expect.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-461) · [LMX adapter: document.lm2:3798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3798) · [mpack-expect.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-471) · [LMX adapter: document.lm2:3798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3798)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_037a3434d1c147ad).

  <a id="reading-method-capi_037a3434d1c147ad"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document\binary\mpack_expect_float_strict`](../../docs/core_catalog/bindings/document.lm2#L6203)

  Читает float. Базовое значение должно быть float, а не double или integer. Это гарантирует отсутствие потери точности.

  **Форма вызова [`mpack_expect_float_strict`](../../docs/core_catalog/bindings/document.lm2#L6203):**

  ```lm2
  document\binary\mpack\mpack_expect_float_strict(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type, если базовое значение не float.

  </details>

  **Реализация C:** [mpack-expect.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-218)

  Источник: [mpack-expect.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-176) · [LMX adapter: document.lm2:6189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6189) · [mpack-expect.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-182) · [LMX adapter: document.lm2:6189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6189)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d4af8c0353aa4bdd).

  <a id="reading-method-capi_d4af8c0353aa4bdd"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

### Строки, байты и специальные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `ctx`, `reader`, `pUInBuf`, `it` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `pDecodedItem`, `value`, `pItem`, `result` | Места для прочитанного элемента или типизированного результата. QCBOR заполняет их при успешном чтении; состояние ошибки хранится в его контексте. |
| `pDateString`, `pBytes`, `pText`, `pBstr`, `pURI`, `pUUID` | Диапазон байтов/текста, вложенный CBOR или место для мантиссы. Представления диапазонов содержат адрес и длину; отдельный MantissaBuffer предоставляет память для результата. |
| `uTagRequirement`, `count` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `size`, `data`, `maxsize`, `buf`, `length` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |

- [`document\binary\QCBORDecode_GetBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L11002)

  Раскодируйте следующий элемент как UUID.

  **Форма вызова [`QCBORDecode_GetBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L11002):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBinaryUUID(input_pCtx input_uTagRequirement input_pUUID)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_TYPE_UUID.

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-3021) · [LMX adapter: document.lm2:10990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10990)

  Источник: [qcbor_spiffy_decode.h:1913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1913) · [LMX adapter: document.lm2:10990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10990) · [qcbor_spiffy_decode.h:1932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1932) · [LMX adapter: document.lm2:10990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10990)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_87927bc4249dc322).

  <a id="reading-method-capi_87927bc4249dc322"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetByteString`](../../docs/core_catalog/bindings/document.lm2#L10492)

  Декодировать следующий элемент как string byte

  **Форма вызова [`QCBORDecode_GetByteString`](../../docs/core_catalog/bindings/document.lm2#L10492):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetByteString(input_pCtx input_pBytes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установлена ошибка QCBOR_ERR_UNEXPECTED_TYPE.

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2527) · [LMX adapter: document.lm2:10483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10483)

  Источник: [qcbor_spiffy_decode.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-460) · [LMX adapter: document.lm2:10483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10483) · [qcbor_spiffy_decode.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-474) · [LMX adapter: document.lm2:10483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10483)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_cef7cbad33ab23d6).

  <a id="reading-method-capi_cef7cbad33ab23d6"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetDateString`](../../docs/core_catalog/bindings/document.lm2#L10943)

  Декодируйте следующий элемент как string даты.

  **Форма вызова [`QCBORDecode_GetDateString`](../../docs/core_catalog/bindings/document.lm2#L10943):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDateString(input_pCtx input_uTagRequirement input_pDateString)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_TYPE_DATE_STRING.

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2673) · [LMX adapter: document.lm2:10931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10931)

  Источник: [qcbor_spiffy_decode.h:1230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1230) · [LMX adapter: document.lm2:10931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10931) · [qcbor_spiffy_decode.h:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1249) · [LMX adapter: document.lm2:10931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10931)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_112f698b009792ed).

  <a id="reading-method-capi_112f698b009792ed"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetDaysString`](../../docs/core_catalog/bindings/document.lm2#L10954)

  Декодируйте следующий элемент как string только с датой.

  **Форма вызова [`QCBORDecode_GetDaysString`](../../docs/core_catalog/bindings/document.lm2#L10954):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDaysString(input_pCtx input_uTagRequirement input_pDateString)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_TYPE_DAYS_STRING.

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2720) · [LMX adapter: document.lm2:10931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10931)

  Источник: [qcbor_spiffy_decode.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1266) · [LMX adapter: document.lm2:10931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10931) · [qcbor_spiffy_decode.h:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1285) · [LMX adapter: document.lm2:10931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10931)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1844462dfbdf800a).

  <a id="reading-method-capi_1844462dfbdf800a"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetEpochDate`](../../docs/core_catalog/bindings/document.lm2#L11079)

  Декодируйте следующий элемент как дату эпохи.

  **Форма вызова [`QCBORDecode_GetEpochDate`](../../docs/core_catalog/bindings/document.lm2#L11079):**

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

  Источник: [qcbor_decode.c:4743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4743) · [qcbor_spiffy_decode.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1302) · [LMX adapter: document.lm2:11060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11060)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_40416f53ff21db76).

  <a id="reading-method-capi_40416f53ff21db76"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetEpochDays`](../../docs/core_catalog/bindings/document.lm2#L11056)

  Декодируйте следующий элемент как дату эпохи с подсчетом дней.

  **Форма вызова [`QCBORDecode_GetEpochDays`](../../docs/core_catalog/bindings/document.lm2#L11056):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDays(input_pCtx input_uTagRequirement input_pnDays)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_TYPE_DAYS_EPOCH.

  Открытая function, см. заголовок qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:4843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4843)

  Источник: [qcbor_decode.c:4839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4839) · [qcbor_spiffy_decode.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1363) · [LMX adapter: document.lm2:11043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11043)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5fc43eeaea282276).

  <a id="reading-method-capi_5fc43eeaea282276"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetMIMEMessage`](../../docs/core_catalog/bindings/document.lm2#L11022)

  Декодируйте следующий элемент как сообщение MIME.

  **Форма вызова [`QCBORDecode_GetMIMEMessage`](../../docs/core_catalog/bindings/document.lm2#L11022):**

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

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2960) · [LMX adapter: document.lm2:11007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11007)

  Источник: [qcbor_spiffy_decode.h:1861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1861) · [LMX adapter: document.lm2:11007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11007) · [qcbor_spiffy_decode.h:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1893) · [LMX adapter: document.lm2:11007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11007)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_4b045a9ddc743e7a).

  <a id="reading-method-capi_4b045a9ddc743e7a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetNext`](../../docs/core_catalog/bindings/document.lm2#L10305)

  Обход предварительного заказа, например QCBORDecode_VGetNext(), без использования состояния внутренней ошибки.

  **Результат:** См. таблицу ошибок декодирования, установленных QCBORDecode_VGetNext().

  Это то же самое, что и QCBORDecode_VGetNext(), за исключением того, что он не устанавливает внутреннюю ошибку декодирования и пытается выполнить декодирование, даже если декодер находится в состоянии ошибки.

  **Форма вызова [`QCBORDecode_GetNext`](../../docs/core_catalog/bindings/document.lm2#L10305):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNext(input_pCtx input_pDecodedItem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:2705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2705)

  Источник: [qcbor_decode.c:2701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2701) · [qcbor_decode.h:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-982) · [LMX adapter: document.lm2:10294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10294)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b0a224d1ec3e7b28).

  <a id="reading-method-capi_b0a224d1ec3e7b28"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetNextWithTags`](../../docs/core_catalog/bindings/document.lm2#L10437)

  Устарело — получает следующий элемент, включая полный список тегов для элемента.

  **Результат:** См. return value для QCBORDecode_GetNext().

  QCBOR_ERR_TOO_MANY_TAGS  . Размер `pTagList` слишком мал.

  Это сохранено для обратной совместимости. Его заменяет QCBORDecode_GetNthTag(), который также возвращает все декодированные теги.

  Это не имеет обратной совместимости по двум причинам. Во-первых, он ограничен элементами `QCBOR_MAX_TAGS_PER_ITEM`, тогда как раньше он был неограничен. Во-вторых, он не будет включать теги, которые QCBOR декодирует внутренне.

  Это работает так же, как QCBORDecode_GetNext(), за исключением того, что он также возвращает список тегов для элемента данных в `pTagList.`.

  Возвращенный здесь нулевой тег является самым дальним от элемента данных. Это противоположно порядку для QCBORDecode_GetNthTag().

  CBOR : у него нет верхней границы или ограничения на количество тегов, которые могут быть связаны с элементом данных, но на практике количество тегов в элементе обычно будет небольшим. Это вернет @ref QCBOR_ERR_TOO_MANY_TAGS, если array в `pTagList` слишком мал, чтобы вместить все теги элемента.

  **Форма вызова [`QCBORDecode_GetNextWithTags`](../../docs/core_catalog/bindings/document.lm2#L10437):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNextWithTags(input_pCtx input_pDecodedItem input_pTagList)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBORTagListOut.

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2783)

  Источник: [qcbor_decode.c:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2779) · [qcbor_decode.h:1587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1587) · [LMX adapter: document.lm2:10417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10417)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_cb8e2c52bfe288b2).

  <a id="reading-method-capi_cb8e2c52bfe288b2"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetNthTag`](../../docs/core_catalog/bindings/document.lm2#L10524)

  Возвращает номера тегов для элемента.

  **Результат:** N-й номер тега или CBOR_TAG_INVALID64.

  Когда QCBOR декодирует элемент, являющийся тегом, он полностью декодирует теги, на которые способен. Теги, которые он не может обработать, помещаются в список в QCBORItem.

  Гнездо тегов. Здесь тег с index 0 содержит элемент данных. Тег с index 1 имеет тег с index 0 и т. д.

  Глубокая вложенность тегов встречается редко, поэтому эта реализация накладывает ограничение на

  **Форма вызова [`QCBORDecode_GetNthTag`](../../docs/core_catalog/bindings/document.lm2#L10524):**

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

  Источник: [qcbor_decode.c:2898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2898) · [qcbor_decode.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1129) · [LMX adapter: document.lm2:10510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10510)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d5ae757195ca7bc1).

  <a id="reading-method-capi_d5ae757195ca7bc1"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetNthTagOfLast`](../../docs/core_catalog/bindings/document.lm2#L13871)

  Возвращает номера тегов для последнего декодированного элемента.

  **Результат:** N-й номер тега или CBOR_TAG_INVALID64.

  Это возвращает теги последнего декодированного элемента.  См. QCBORDecode_GetNthTag(). Это особенно полезно для изящных function декодирования, которые не возвращают `QCBORItem`.

  Это не работает для QCBORDecode_GetNext(),
  QCBORDecode_PeekNext(), QCBORDecode_VPeekNext()  или QCBORDecode_VGetNextConsume(), но все они возвращают

  **Форма вызова [`QCBORDecode_GetNthTagOfLast`](../../docs/core_catalog/bindings/document.lm2#L13871):**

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

  Источник: [qcbor_decode.c:2925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2925) · [qcbor_decode.h:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1166) · [LMX adapter: document.lm2:13859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13859)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_cc95a573f602c605).

  <a id="reading-method-capi_cc95a573f602c605"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetNull`](../../docs/core_catalog/bindings/document.lm2#L14000)

  Декодируйте следующий элемент как нуль.

  **Форма вызова [`QCBORDecode_GetNull`](../../docs/core_catalog/bindings/document.lm2#L14000):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNull(input_pCtx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ноль. Причина вызова — проверить, возвращается ли ошибка или нет, указывая, является ли элемент нулевым CBOR. Если это не так, то выставляется ошибка `QCBOR_ERR_UNEXPECTED_TYPE`.

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2617) · [LMX adapter: document.lm2:13966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13966)

  Источник: [qcbor_spiffy_decode.h:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1154) · [LMX adapter: document.lm2:13966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13966) · [qcbor_spiffy_decode.h:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1165) · [LMX adapter: document.lm2:13966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13966)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_db2cb44ee7e57ee0).

  <a id="reading-method-capi_db2cb44ee7e57ee0"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetSimple`](../../docs/core_catalog/bindings/document.lm2#L10649)

  Декодируйте следующий элемент как простое значение CBOR.

  **Форма вызова [`QCBORDecode_GetSimple`](../../docs/core_catalog/bindings/document.lm2#L10649):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetSimple(input_pCtx input_puSimpleValue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:4657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4657)

  Источник: [qcbor_decode.c:4653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4653) · [qcbor_spiffy_decode.h:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1199) · [LMX adapter: document.lm2:10639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10639)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9fda14ebdc9eacf6).

  <a id="reading-method-capi_9fda14ebdc9eacf6"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetTextString`](../../docs/core_catalog/bindings/document.lm2#L10505)

  Декодируйте следующий элемент как текстовую string.

  **Форма вызова [`QCBORDecode_GetTextString`](../../docs/core_catalog/bindings/document.lm2#L10505):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetTextString(input_pCtx input_pText)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установлена ошибка QCBOR_ERR_UNEXPECTED_TYPE.

  Это не переводит окончания строк. См. QCBOREncode_AddText() для обсуждения окончания строк в CBOR.

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2571) · [LMX adapter: document.lm2:10496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10496)

  Источник: [qcbor_spiffy_decode.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-488) · [LMX adapter: document.lm2:10496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10496) · [qcbor_spiffy_decode.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-504) · [LMX adapter: document.lm2:10496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10496)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c752c68d97cb1a7c).

  <a id="reading-method-capi_c752c68d97cb1a7c"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetURI`](../../docs/core_catalog/bindings/document.lm2#L10986)

  Раскодируйте следующий элемент как URI.

  **Форма вызова [`QCBORDecode_GetURI`](../../docs/core_catalog/bindings/document.lm2#L10986):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetURI(input_pCtx input_uTagRequirement input_pURI)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_TYPE_URI.

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2769) · [LMX adapter: document.lm2:10974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10974)

  Источник: [qcbor_spiffy_decode.h:1715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1715) · [LMX adapter: document.lm2:10974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10974) · [qcbor_spiffy_decode.h:1734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1734) · [LMX adapter: document.lm2:10974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10974)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c29ae75e9a8d8d5a).

  <a id="reading-method-capi_c29ae75e9a8d8d5a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetUndefined`](../../docs/core_catalog/bindings/document.lm2#L14007)

  Декодируйте следующий элемент как CBOR "undefined" item.

  **Форма вызова [`QCBORDecode_GetUndefined`](../../docs/core_catalog/bindings/document.lm2#L14007):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUndefined(input_pCtx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  неопределенный. Причиной этого вызова является проверка того, возвращается ли ошибка или нет, указывающая, является ли элемент неопределенным элементом CBOR. Если это не так, то выставляется ошибка `QCBOR_ERR_UNEXPECTED_TYPE`.

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2644) · [LMX adapter: document.lm2:13966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13966)

  Источник: [qcbor_spiffy_decode.h:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1176) · [LMX adapter: document.lm2:13966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13966) · [qcbor_spiffy_decode.h:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1188) · [LMX adapter: document.lm2:13966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13966)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7d2eb9efd5c3f890).

  <a id="reading-method-capi_7d2eb9efd5c3f890"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_IsTagged`](../../docs/core_catalog/bindings/document.lm2#L10546)

  Устарело. Определите, является ли элемент CBOR определенным тегом.

  **Результат:** true, если он был помечен, и false, если нет.

  См. QCBORDecode_GetNext() для основного описания обработки тегов. Для тегов, которые не полностью декодированы, bit, соответствующий тегу, устанавливается в `uTagBits` в `QCBORItem`. Конкретный bit зависит от внутренней таблицы сопоставлений. Эта function проверяет наличие установленных bit в таблице сопоставлений.

  Обычно реализация протокола просто хочет знать, присутствует ли конкретный тег. Вот что это дает. Чтобы получить полный список тегов элемента данных, см. QCBORDecode_GetNextWithTags().

  Также см. QCBORDecode_SetCallerConfiguredTagList(), чтобы узнать о способах добавления новых тегов во внутренний список, чтобы их можно было проверить с помощью этой function.

  **Форма вызова [`QCBORDecode_IsTagged`](../../docs/core_catalog/bindings/document.lm2#L10546):**

  ```lm2
  document\binary\qcbor\QCBORDecode_IsTagged(input_pCtx input_pItem input_uTag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:2826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2826)

  Источник: [qcbor_decode.c:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2822) · [qcbor_decode.h:1556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1556) · [LMX adapter: document.lm2:10529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10529)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_571879618416c0c7).

  <a id="reading-method-capi_571879618416c0c7"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_PeekNext`](../../docs/core_catalog/bindings/document.lm2#L10313)

  Получите следующий элемент данных, не потребляя его, без использования состояния внутренней ошибки.

  **Форма вызова [`QCBORDecode_PeekNext`](../../docs/core_catalog/bindings/document.lm2#L10313):**

  ```lm2
  document\binary\qcbor\QCBORDecode_PeekNext(input_pCtx input_pDecodedItem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:2721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2721)

  Источник: [qcbor_decode.c:2717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2717) · [qcbor_decode.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1052) · [LMX adapter: document.lm2:10294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10294)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f87265f93f97a317).

  <a id="reading-method-capi_f87265f93f97a317"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_Private_GetMIME`](../../docs/core_catalog/bindings/document.lm2#L13888)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetMIME`](../../docs/core_catalog/bindings/document.lm2#L13888):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetMIME(input_uTagRequirement input_pItem input_pMessage input_pbIsTag257)
  ```

  **Реализация C:** [qcbor_decode.c:5035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5035)

  Источник: [qcbor_spiffy_decode.h:2173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2173) · [LMX adapter: document.lm2:13876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13876) · [qcbor_spiffy_decode.h:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2175) · [LMX adapter: document.lm2:13876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13876)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_302e9db6f3f24ce6).

  <a id="reading-method-capi_302e9db6f3f24ce6"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_Private_GetTaggedString`](../../docs/core_catalog/bindings/document.lm2#L9142)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetTaggedString`](../../docs/core_catalog/bindings/document.lm2#L9142):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetTaggedString(input_pCtx input_TagSpec input_pBstr)
  ```

  **Реализация C:** [qcbor_decode.c:4888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4888)

  Источник: [qcbor_spiffy_decode.h:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2151) · [LMX adapter: document.lm2:9132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9132) · [qcbor_spiffy_decode.h:2153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2153) · [LMX adapter: document.lm2:9132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9132)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f0cecab83943d12d).

  <a id="reading-method-capi_f0cecab83943d12d"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\QCBORDecode_SetCallerConfiguredTagList`](../../docs/core_catalog/bindings/document.lm2#L10559)

  Устарело — настройте список распознаваемых тегов, выбранных вызывающим абонентом.

  **Форма вызова [`QCBORDecode_SetCallerConfiguredTagList`](../../docs/core_catalog/bindings/document.lm2#L10559):**

  ```lm2
  document\binary\qcbor\QCBORDecode_SetCallerConfiguredTagList(input_pCtx input_pTagList)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая общедоступная function, см. заголовочный файл.

  </details>

  **Реализация C:** [qcbor_decode.c:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-698)

  Источник: [qcbor_decode.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-694) · [qcbor_decode.h:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1542) · [LMX adapter: document.lm2:10551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10551)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0167fbf710a5c6d6).

  <a id="reading-method-capi_0167fbf710a5c6d6"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document\binary\QCBORDecode_VGetNext`](../../docs/core_catalog/bindings/document.lm2#L10324)

  Получите следующий элемент (integer, string byte, array...) при предварительном обходе дерева CBOR.

  **Пример из документации:**

  ```c
  Data Item           Nesting Level
  integer                     0
  byte string                 0
  ```

  **Форма вызова [`QCBORDecode_VGetNext`](../../docs/core_catalog/bindings/document.lm2#L10324):**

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

  Источник: [qcbor_decode.c:2762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2762) · [qcbor_decode.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-799) · [LMX adapter: document.lm2:10317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10317)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0abfc7e49af93ae4).

  <a id="reading-method-capi_0abfc7e49af93ae4"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_VGetNextConsume`](../../docs/core_catalog/bindings/document.lm2#L10331)

  Получите следующий элемент, полностью воспользовавшись им, если это карта или array.

  **Форма вызова [`QCBORDecode_VGetNextConsume`](../../docs/core_catalog/bindings/document.lm2#L10331):**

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

  Источник: [qcbor_decode.c:3199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3199) · [qcbor_decode.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-999) · [LMX adapter: document.lm2:10317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10317)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d45699224b6002f6).

  <a id="reading-method-capi_d45699224b6002f6"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_VPeekNext`](../../docs/core_catalog/bindings/document.lm2#L10344)

  Получите следующий элемент данных, не потребляя его.

  **Форма вызова [`QCBORDecode_VPeekNext`](../../docs/core_catalog/bindings/document.lm2#L10344):**

  ```lm2
  document\binary\qcbor\QCBORDecode_VPeekNext(input_pCtx input_pDecodedItem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pDecodedItem.

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:2739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2739)

  Источник: [qcbor_decode.c:2735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2735) · [qcbor_decode.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1025) · [LMX adapter: document.lm2:10317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10317)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a3fcb4a007d8fc69).

  <a id="reading-method-capi_a3fcb4a007d8fc69"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\UsefulInputBuf_GetByte`](../../docs/core_catalog/bindings/document.lm2#L14325)

  Получить byte из input buffer.

  **Результат:** byte.

  Это потребляет byte 1 из input buffer, возвращает его и перемещает курсор позиции на 1.

  Если в buffer нет byte 1, для byte будет возвращен 0 и будет введено состояние ошибки. Чтобы узнать, было ли возвращенное значение 0 ошибочным или реальным значением, необходимо проверить состояние ошибки.  Если возможно, отложите это до тех пор, пока все значения не будут получены, чтобы код был меньше и проще, но если это невозможно, можно вызвать UsefulInputBuf_GetError(). Кроме того, в состоянии ошибки UsefulInputBuf_GetBytes() возвращает `NULL` *или `ptr` из UsefulInputBuf_GetUsefulBuf() равен `NULL.`.

  **Форма вызова [`UsefulInputBuf_GetByte`](../../docs/core_catalog/bindings/document.lm2#L14325):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetByte(input_pUInBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2377) · [LMX adapter: document.lm2:14313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14313)

  Источник: [UsefulBuf.h:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1598) · [LMX adapter: document.lm2:14313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14313) · [UsefulBuf.h:1617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1617) · [LMX adapter: document.lm2:14313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14313)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b5256344326e9b1d).

  <a id="reading-method-capi_b5256344326e9b1d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\UsefulInputBuf_GetBytes`](../../docs/core_catalog/bindings/document.lm2#L13495)

  Получить pointer на byte из input buffer.

  **Результат:** pointer на byte.

  Это потребляет `uNum` byte из input buffer. Это возвращает pointer на начало byte `uNum`.

  Если во input buffer нет byte `uNum`, будет возвращен `NULL` и произойдет вход в состояние ошибки.

  Это переместит курсор позиции на `uNum` byte.

  **Форма вызова [`UsefulInputBuf_GetBytes`](../../docs/core_catalog/bindings/document.lm2#L13495):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetBytes(input_pUInBuf input_uNum)
  ```

  <a id="worked-capi_2af1126e5036cbb9"></a>
  **Пример на LMX · `UsefulInputBuf_GetBytes`**

  Сохраним адрес, возвращённый `UsefulInputBuf_GetBytes`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@ document\binary\qcbor\UsefulInputBuf_GetBytes(pUInBuf uNum)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function — см. UsefulBuf.h.

  Ядро UsefulInputBuf — потреблять byte, не выходя за пределы buffer.

  Рецензенты кода: этот FUNCTION делает POINTER MATH

  </details>

  **Реализация C:** [UsefulBuf.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-455)

  Источник: [UsefulBuf.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-448) · [UsefulBuf.h:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1560) · [LMX adapter: document.lm2:13484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13484)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2af1126e5036cbb9).

  <a id="reading-method-capi_2af1126e5036cbb9"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\base64_decode_binary`](../../docs/core_catalog/bindings/document.lm2#L631)

  Декодируйте string EBCDIC в обычный текст.

  **Результат:** длина простой текстовой string

  **Форма вызова [`apr_base64_decode_binary`](../../docs/core_catalog/bindings/document.lm2#L631):**

  ```lm2
  document\binary\apr_util\base64_decode_binary(input_plain_dst input_coded_src)
  ```

  **Реализация C:** [apr_base64.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-165)

  Источник: [apr_base64.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-99) · [LMX adapter: document.lm2:622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-622) · [apr_base64.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-105) · [LMX adapter: document.lm2:622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-622)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_998d539a33ca6761).

  <a id="reading-method-capi_998d539a33ca6761"></a>

  [По теме: Как Base64 переносит binary data через текстовый канал](../read.html?doc=html/reading/base64.ru.md&lang=ru)

- [`document\binary\cbor_value_get_byte_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L15836)

  **Форма вызова [`cbor_value_get_byte_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L15836):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_byte_string_chunk(input_value input_bufferptr input_len input_next)
  ```

  **Реализация в заголовке:** [cbor.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-555) · [LMX adapter: document.lm2:15824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15824)

  Источник: [cbor.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-555) · [LMX adapter: document.lm2:15824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15824)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_745d8feb8134ec17).

  <a id="reading-method-capi_745d8feb8134ec17"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\cbor_value_get_next_byte`](../../docs/core_catalog/bindings/document.lm2#L16231)

  **Форма вызова [`cbor_value_get_next_byte`](../../docs/core_catalog/bindings/document.lm2#L16231):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_next_byte(input_it)
  ```

  **Реализация в заголовке:** [cbor.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-362) · [LMX adapter: document.lm2:16226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16226)

  Источник: [cbor.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-362) · [LMX adapter: document.lm2:16226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16226)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_50ebc140b4cc9e85).

  <a id="reading-method-capi_50ebc140b4cc9e85"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cbor_value_get_simple_type`](../../docs/core_catalog/bindings/document.lm2#L16086)

  **Форма вызова [`cbor_value_get_simple_type`](../../docs/core_catalog/bindings/document.lm2#L16086):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_simple_type(input_value input_result)
  ```

  **Реализация в заголовке:** [cbor.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-403) · [LMX adapter: document.lm2:16079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16079)

  Источник: [cbor.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-403) · [LMX adapter: document.lm2:16079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16079)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_b5abf7e95ffd8633).

  <a id="reading-method-capi_b5abf7e95ffd8633"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cbor_value_get_string_chunk_size`](../../docs/core_catalog/bindings/document.lm2#L16024)

  **Форма вызова [`cbor_value_get_string_chunk_size`](../../docs/core_catalog/bindings/document.lm2#L16024):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_string_chunk_size(input_value input_len)
  ```

  **Реализация в заголовке:** [cbor.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-520) · [LMX adapter: document.lm2:16017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16017)

  Источник: [cbor.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-520) · [LMX adapter: document.lm2:16017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16017)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_2346d1c8bc5f4324).

  <a id="reading-method-capi_2346d1c8bc5f4324"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\cbor_value_get_string_length`](../../docs/core_catalog/bindings/document.lm2#L16056)

  **Форма вызова [`cbor_value_get_string_length`](../../docs/core_catalog/bindings/document.lm2#L16056):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_string_length(input_value input_length)
  ```

  **Реализация в заголовке:** [cbor.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-473) · [LMX adapter: document.lm2:16028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16028)

  Источник: [cbor.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-473) · [LMX adapter: document.lm2:16028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16028)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_c2df0e994bc29db2).

  <a id="reading-method-capi_c2df0e994bc29db2"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\cbor_value_get_tag`](../../docs/core_catalog/bindings/document.lm2#L15860)

  **Форма вызова [`cbor_value_get_tag`](../../docs/core_catalog/bindings/document.lm2#L15860):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_tag(input_value input_result)
  ```

  **Реализация в заголовке:** [cbor.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-459) · [LMX adapter: document.lm2:15853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15853)

  Источник: [cbor.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-459) · [LMX adapter: document.lm2:15853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15853)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_475fe9fe7f66dbfe).

  <a id="reading-method-capi_475fe9fe7f66dbfe"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cbor_value_get_text_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L15786)

  **Форма вызова [`cbor_value_get_text_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L15786):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_text_string_chunk(input_value input_bufferptr input_len input_next)
  ```

  **Реализация в заголовке:** [cbor.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-549) · [LMX adapter: document.lm2:15775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15775)

  Источник: [cbor.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-549) · [LMX adapter: document.lm2:15775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15775)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_7bd60831b10373ad).

  <a id="reading-method-capi_7bd60831b10373ad"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\cmp_read_bin`](../../docs/core_catalog/bindings/document.lm2#L1157)

  Считывает упакованные двоичные данные с серверной части.

  **Форма вызова [`cmp_read_bin`](../../docs/core_catalog/bindings/document.lm2#L1157):**

  ```lm2
  document\binary\cmp\cmp_read_bin(input_ctx input_data input_size)
  ```

  **Реализация C:** [cmp.c:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2396)

  Источник: [cmp.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-308) · [LMX adapter: document.lm2:1145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1145) · [cmp.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-309) · [LMX adapter: document.lm2:1145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1145)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_7220f2a38690864d).

  <a id="reading-method-capi_7220f2a38690864d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_bin_size`](../../docs/core_catalog/bindings/document.lm2#L1725)

  Считывает размер упакованных двоичных данных с серверной части.

  **Форма вызова [`cmp_read_bin_size`](../../docs/core_catalog/bindings/document.lm2#L1725):**

  ```lm2
  document\binary\cmp\cmp_read_bin_size(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:2378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2378)

  Источник: [cmp.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-305) · [LMX adapter: document.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1708) · [cmp.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-306) · [LMX adapter: document.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1708)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_84ad69c964891e61).

  <a id="reading-method-capi_84ad69c964891e61"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_ext`](../../docs/core_catalog/bindings/document.lm2#L1601)

  Считывает расширенный type из серверной части

  **Форма вызова [`cmp_read_ext`](../../docs/core_catalog/bindings/document.lm2#L1601):**

  ```lm2
  document\binary\cmp\cmp_read_ext(input_ctx input_type input_size input_data)
  ```

  **Реализация C:** [cmp.c:2690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2690)

  Источник: [cmp.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-320) · [LMX adapter: document.lm2:1587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1587) · [cmp.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-321) · [LMX adapter: document.lm2:1587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1587)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_8a0537806914a32c).

  <a id="reading-method-capi_8a0537806914a32c"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_ext16`](../../docs/core_catalog/bindings/document.lm2#L1558)

  **Форма вызова [`cmp_read_ext16`](../../docs/core_catalog/bindings/document.lm2#L1558):**

  ```lm2
  document\binary\cmp\cmp_read_ext16(input_ctx input_type input_size input_data)
  ```

  **Реализация C:** [cmp.c:2627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2627)

  Источник: [cmp.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-501) · [LMX adapter: document.lm2:1545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1545)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_2bb7e4a7d205b27a).

  <a id="reading-method-capi_2bb7e4a7d205b27a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1540)

  **Форма вызова [`cmp_read_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1540):**

  ```lm2
  document\binary\cmp\cmp_read_ext16_marker(input_ctx input_type input_size)
  ```

  **Реализация C:** [cmp.c:2610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2610)

  Источник: [cmp.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-500) · [LMX adapter: document.lm2:1530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1530)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_b59c60a9923f76a9).

  <a id="reading-method-capi_b59c60a9923f76a9"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_ext32`](../../docs/core_catalog/bindings/document.lm2#L1611)

  **Форма вызова [`cmp_read_ext32`](../../docs/core_catalog/bindings/document.lm2#L1611):**

  ```lm2
  document\binary\cmp\cmp_read_ext32(input_ctx input_type input_size input_data)
  ```

  **Реализация C:** [cmp.c:2655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2655)

  Источник: [cmp.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-503) · [LMX adapter: document.lm2:1587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1587)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_129ac3d148b97f9c).

  <a id="reading-method-capi_129ac3d148b97f9c"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L1573)

  **Форма вызова [`cmp_read_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L1573):**

  ```lm2
  document\binary\cmp\cmp_read_ext32_marker(input_ctx input_type input_size)
  ```

  **Реализация C:** [cmp.c:2638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2638)

  Источник: [cmp.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-502) · [LMX adapter: document.lm2:1563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1563)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_3cee855ee91387f2).

  <a id="reading-method-capi_3cee855ee91387f2"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_ext8`](../../docs/core_catalog/bindings/document.lm2#L1644)

  **Форма вызова [`cmp_read_ext8`](../../docs/core_catalog/bindings/document.lm2#L1644):**

  ```lm2
  document\binary\cmp\cmp_read_ext8(input_ctx input_type input_size input_data)
  ```

  **Реализация C:** [cmp.c:2599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2599)

  Источник: [cmp.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-499) · [LMX adapter: document.lm2:1631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1631)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_60f435cd58d7a79c).

  <a id="reading-method-capi_60f435cd58d7a79c"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1626)

  **Форма вызова [`cmp_read_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1626):**

  ```lm2
  document\binary\cmp\cmp_read_ext8_marker(input_ctx input_type input_size)
  ```

  **Реализация C:** [cmp.c:2582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2582)

  Источник: [cmp.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-498) · [LMX adapter: document.lm2:1616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1616)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_54b7c40f758854bd).

  <a id="reading-method-capi_54b7c40f758854bd"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L1582)

  Считывает маркер расширенного type из серверной части.

  **Форма вызова [`cmp_read_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L1582):**

  ```lm2
  document\binary\cmp\cmp_read_ext_marker(input_ctx input_type input_size)
  ```

  **Реализация C:** [cmp.c:2666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2666)

  Источник: [cmp.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-317) · [LMX adapter: document.lm2:1563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1563) · [cmp.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-318) · [LMX adapter: document.lm2:1563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1563)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_fef7bf9cb72772a6).

  <a id="reading-method-capi_fef7bf9cb72772a6"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_fixext1`](../../docs/core_catalog/bindings/document.lm2#L1493)

  **Форма вызова [`cmp_read_fixext1`](../../docs/core_catalog/bindings/document.lm2#L1493):**

  ```lm2
  document\binary\cmp\cmp_read_fixext1(input_ctx input_type input_data)
  ```

  **Реализация C:** [cmp.c:2467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2467)

  Источник: [cmp.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-488) · [LMX adapter: document.lm2:1483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1483)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_2926223a009f50f0).

  <a id="reading-method-capi_2926223a009f50f0"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_fixext16`](../../docs/core_catalog/bindings/document.lm2#L1501)

  **Форма вызова [`cmp_read_fixext16`](../../docs/core_catalog/bindings/document.lm2#L1501):**

  ```lm2
  document\binary\cmp\cmp_read_fixext16(input_ctx input_type input_data)
  ```

  **Реализация C:** [cmp.c:2571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2571)

  Источник: [cmp.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-496) · [LMX adapter: document.lm2:1483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1483)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_8f2b5e983bb08fc5).

  <a id="reading-method-capi_8f2b5e983bb08fc5"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1450)

  **Форма вызова [`cmp_read_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1450):**

  ```lm2
  document\binary\cmp\cmp_read_fixext16_marker(input_ctx input_type)
  ```

  **Реализация C:** [cmp.c:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2556)

  Источник: [cmp.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-495) · [LMX adapter: document.lm2:1442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1442)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_a90b7bcad1e71f92).

  <a id="reading-method-capi_a90b7bcad1e71f92"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L1457)

  **Форма вызова [`cmp_read_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L1457):**

  ```lm2
  document\binary\cmp\cmp_read_fixext1_marker(input_ctx input_type)
  ```

  **Реализация C:** [cmp.c:2452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2452)

  Источник: [cmp.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-487) · [LMX adapter: document.lm2:1442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1442)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_d079766e66ff1e7e).

  <a id="reading-method-capi_d079766e66ff1e7e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_fixext2`](../../docs/core_catalog/bindings/document.lm2#L1509)

  **Форма вызова [`cmp_read_fixext2`](../../docs/core_catalog/bindings/document.lm2#L1509):**

  ```lm2
  document\binary\cmp\cmp_read_fixext2(input_ctx input_type input_data)
  ```

  **Реализация C:** [cmp.c:2493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2493)

  Источник: [cmp.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-490) · [LMX adapter: document.lm2:1483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1483)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_7ba8c85e586a504e).

  <a id="reading-method-capi_7ba8c85e586a504e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L1464)

  **Форма вызова [`cmp_read_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L1464):**

  ```lm2
  document\binary\cmp\cmp_read_fixext2_marker(input_ctx input_type)
  ```

  **Реализация C:** [cmp.c:2478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2478)

  Источник: [cmp.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-489) · [LMX adapter: document.lm2:1442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1442)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_849012147dd26c29).

  <a id="reading-method-capi_849012147dd26c29"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_fixext4`](../../docs/core_catalog/bindings/document.lm2#L1517)

  **Форма вызова [`cmp_read_fixext4`](../../docs/core_catalog/bindings/document.lm2#L1517):**

  ```lm2
  document\binary\cmp\cmp_read_fixext4(input_ctx input_type input_data)
  ```

  **Реализация C:** [cmp.c:2519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2519)

  Источник: [cmp.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-492) · [LMX adapter: document.lm2:1483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1483)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_6b913f724dc83d07).

  <a id="reading-method-capi_6b913f724dc83d07"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L1471)

  **Форма вызова [`cmp_read_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L1471):**

  ```lm2
  document\binary\cmp\cmp_read_fixext4_marker(input_ctx input_type)
  ```

  **Реализация C:** [cmp.c:2504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2504)

  Источник: [cmp.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-491) · [LMX adapter: document.lm2:1442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1442)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_2e2daa0b1e32d56f).

  <a id="reading-method-capi_2e2daa0b1e32d56f"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_fixext8`](../../docs/core_catalog/bindings/document.lm2#L1525)

  **Форма вызова [`cmp_read_fixext8`](../../docs/core_catalog/bindings/document.lm2#L1525):**

  ```lm2
  document\binary\cmp\cmp_read_fixext8(input_ctx input_type input_data)
  ```

  **Реализация C:** [cmp.c:2545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2545)

  Источник: [cmp.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-494) · [LMX adapter: document.lm2:1483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1483)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_a53d847888eb325b).

  <a id="reading-method-capi_a53d847888eb325b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1478)

  **Форма вызова [`cmp_read_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1478):**

  ```lm2
  document\binary\cmp\cmp_read_fixext8_marker(input_ctx input_type)
  ```

  **Реализация C:** [cmp.c:2530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2530)

  Источник: [cmp.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-493) · [LMX adapter: document.lm2:1442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1442)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_2e4ec09e597106dd).

  <a id="reading-method-capi_2e4ec09e597106dd"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_nil`](../../docs/core_catalog/bindings/document.lm2#L2320)

  "Reads" (больше похоже на "skips") значение NULL из серверной части.

  **Форма вызова [`cmp_read_nil`](../../docs/core_catalog/bindings/document.lm2#L2320):**

  ```lm2
  document\binary\cmp\cmp_read_nil(input_ctx)
  ```

  **Реализация C:** [cmp.c:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2285)

  Источник: [cmp.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-284) · [LMX adapter: document.lm2:2313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2313) · [cmp.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-285) · [LMX adapter: document.lm2:2313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2313)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_3a911def11096667).

  <a id="reading-method-capi_3a911def11096667"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_str`](../../docs/core_catalog/bindings/document.lm2#L1174)

  Считывает string из серверной части; согласно спецификации, данные string должны быть закодированы с помощью UTF-8,.

  **Форма вызова [`cmp_read_str`](../../docs/core_catalog/bindings/document.lm2#L1174):**

  ```lm2
  document\binary\cmp\cmp_read_str(input_ctx input_data input_size)
  ```

  **Реализация C:** [cmp.c:2355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2355)

  Источник: [cmp.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-299) · [LMX adapter: document.lm2:1162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1162) · [cmp.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-303) · [LMX adapter: document.lm2:1162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1162)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_504de11b9f9bc047).

  <a id="reading-method-capi_504de11b9f9bc047"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\cmp_read_str_size`](../../docs/core_catalog/bindings/document.lm2#L1741)

  Считывает размер string из серверной части

  **Форма вызова [`cmp_read_str_size`](../../docs/core_catalog/bindings/document.lm2#L1741):**

  ```lm2
  document\binary\cmp\cmp_read_str_size(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:2336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2336)

  Источник: [cmp.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-296) · [LMX adapter: document.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1708) · [cmp.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-297) · [LMX adapter: document.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1708)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_9bb4d90b6f6703fd).

  <a id="reading-method-capi_9bb4d90b6f6703fd"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\mpack_done_bin`](../../docs/core_catalog/bindings/document.lm2#L6440)

  mpack_done_bin(mpack_reader_t* читатель)

  **Форма вызова [`mpack_done_bin`](../../docs/core_catalog/bindings/document.lm2#L6440):**

  ```lm2
  document\binary\mpack\mpack_done_bin(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Завершает чтение двоичного объекта данных.

  Это будет отслеживать чтение, чтобы гарантировать, что прочитано правильное количество byte.

  </details>

  **Реализация в заголовке:** [mpack-reader.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-794) · [LMX adapter: document.lm2:6422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6422)

  Источник: [mpack-reader.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-787) · [LMX adapter: document.lm2:6422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6422) · [mpack-reader.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-794) · [LMX adapter: document.lm2:6422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6422)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_76e486aef97526b1).

  <a id="reading-method-capi_76e486aef97526b1"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_done_ext`](../../docs/core_catalog/bindings/document.lm2#L6446)

  mpack_done_ext(mpack_reader_t* читатель)

  **Форма вызова [`mpack_done_ext`](../../docs/core_catalog/bindings/document.lm2#L6446):**

  ```lm2
  document\binary\mpack\mpack_done_ext(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Завершает чтение двоичного объекта расширенного type.

  Это будет отслеживать чтение, чтобы гарантировать, что прочитано правильное количество byte.

  примечание: для этого требуется `MPACK_EXTENSIONS`.

  </details>

  **Реализация в заголовке:** [mpack-reader.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-808) · [LMX adapter: document.lm2:6422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6422)

  Источник: [mpack-reader.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-799) · [LMX adapter: document.lm2:6422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6422) · [mpack-reader.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-808) · [LMX adapter: document.lm2:6422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6422)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d9269ae8662241ac).

  <a id="reading-method-capi_d9269ae8662241ac"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_done_str`](../../docs/core_catalog/bindings/document.lm2#L6458)

  mpack_done_str(mpack_reader_t* читатель)

  **Форма вызова [`mpack_done_str`](../../docs/core_catalog/bindings/document.lm2#L6458):**

  ```lm2
  document\binary\mpack\mpack_done_str(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Завершает чтение string.

  Это будет отслеживать чтение, чтобы гарантировать, что прочитано правильное количество byte.

  </details>

  **Реализация в заголовке:** [mpack-reader.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-783) · [LMX adapter: document.lm2:6422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6422)

  Источник: [mpack-reader.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-776) · [LMX adapter: document.lm2:6422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6422) · [mpack-reader.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-783) · [LMX adapter: document.lm2:6422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6422)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_8d5c5547070ece5b).

  <a id="reading-method-capi_8d5c5547070ece5b"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\mpack_expect_bin`](../../docs/core_catalog/bindings/document.lm2#L6368)

  Считывает начало двоичного объекта, возвращая его размер в byte.

  **Форма вызова [`mpack_expect_bin`](../../docs/core_catalog/bindings/document.lm2#L6368):**

  ```lm2
  document\binary\mpack\mpack_expect_bin(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_bin`() , который должен вызываться после того, как все byte будут прочитаны.

  mpack_error_type возникает, если значение не является двоичным двоичным объектом.

  </details>

  **Реализация C:** [mpack-expect.c:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-555)

  Источник: [mpack-expect.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1093) · [LMX adapter: document.lm2:6356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6356) · [mpack-expect.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1102) · [LMX adapter: document.lm2:6356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6356)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_61ba915b28277fbb).

  <a id="reading-method-capi_61ba915b28277fbb"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_bin_alloc`](../../docs/core_catalog/bindings/document.lm2#L4532)

  Считывает двоичный объект с заданным общим максимальным размером, выделяя для него storage.

  **Форма вызова [`mpack_expect_bin_alloc`](../../docs/core_catalog/bindings/document.lm2#L4532):**

  ```lm2
  document\binary\mpack\mpack_expect_bin_alloc(input_reader input_maxsize input_size)
  ```

  **Реализация C:** [mpack-expect.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-717)

  Источник: [mpack-expect.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1161) · [LMX adapter: document.lm2:4521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4521) · [mpack-expect.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1164) · [LMX adapter: document.lm2:4521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4521)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_4bec8d8708d6a29a).

  <a id="reading-method-capi_4bec8d8708d6a29a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_bin_buf`](../../docs/core_catalog/bindings/document.lm2#L4141)

  Считывает двоичный объект в заданный buffer, возвращая его размер в byte.

  **Форма вызова [`mpack_expect_bin_buf`](../../docs/core_catalog/bindings/document.lm2#L4141):**

  ```lm2
  document\binary\mpack\mpack_expect_bin_buf(input_reader input_buf input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для совместимости будет принято, является ли базовый type строковым или двоичным (поскольку в MessagePack 1.0 string и двоичные данные были объединены в type "raw", который стал string в 1.1).

  </details>

  **Реализация C:** [mpack-expect.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-563)

  Источник: [mpack-expect.h:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1140) · [LMX adapter: document.lm2:4130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4130) · [mpack-expect.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1147) · [LMX adapter: document.lm2:4130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4130)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_80f6b11f7740e8a4).

  <a id="reading-method-capi_80f6b11f7740e8a4"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_bin_max`](../../docs/core_catalog/bindings/document.lm2#L4669)

  Считывает начало двоичного объекта, вызывая ошибку, если его длина не превышает заданного количества byte.

  **Форма вызова [`mpack_expect_bin_max`](../../docs/core_catalog/bindings/document.lm2#L4669):**

  ```lm2
  document\binary\mpack\mpack_expect_bin_max(input_reader input_maxsize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_bin`() , который должен вызываться после того, как все byte будут прочитаны.

  mpack_error_type возникает, если значение не является двоичным объектом или его длина не совпадает.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1115) · [LMX adapter: document.lm2:4660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4660)

  Источник: [mpack-expect.h:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1104) · [LMX adapter: document.lm2:4660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4660) · [mpack-expect.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1115) · [LMX adapter: document.lm2:4660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4660)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_9df0f8b5a44253a4).

  <a id="reading-method-capi_9df0f8b5a44253a4"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_bin_size`](../../docs/core_catalog/bindings/document.lm2#L4610)

  Считывает начало двоичного объекта, вызывая ошибку, если его длина не соответствует заданному количеству byte.

  **Форма вызова [`mpack_expect_bin_size`](../../docs/core_catalog/bindings/document.lm2#L4610):**

  ```lm2
  document\binary\mpack\mpack_expect_bin_size(input_reader input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_bin`() , который должен вызываться после того, как все byte будут прочитаны.

  mpack_error_type, если значение не является двоичным объектом или его размер не соответствует.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1135) · [LMX adapter: document.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4596)

  Источник: [mpack-expect.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1124) · [LMX adapter: document.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4596) · [mpack-expect.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1135) · [LMX adapter: document.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4596)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_cda85440eb3820c2).

  <a id="reading-method-capi_cda85440eb3820c2"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_bin_size_buf`](../../docs/core_catalog/bindings/document.lm2#L4266)

  Считывает двоичный объект с точным заданным размером в заданный buffer.

  **Форма вызова [`mpack_expect_bin_size_buf`](../../docs/core_catalog/bindings/document.lm2#L4266):**

  ```lm2
  document\binary\mpack\mpack_expect_bin_size_buf(input_reader input_buf input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В целях совместимости принимается, если базовый type является строковым или двоичным (поскольку в MessagePack 1.0 string и двоичные данные были объединены в type "raw", который стал string в 1.1.)

  mpack_error_type , если значение не является двоичным объектом или его размер не совпадает.

  </details>

  **Реализация C:** [mpack-expect.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-580)

  Источник: [mpack-expect.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1149) · [LMX adapter: document.lm2:4256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4256) · [mpack-expect.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1159) · [LMX adapter: document.lm2:4256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4256)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_0d3fce4a8d03949e).

  <a id="reading-method-capi_0d3fce4a8d03949e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_cstr`](../../docs/core_catalog/bindings/document.lm2#L4155)

  Считывает string в заданный buffer, проверяет, что она не содержит null terminator, и добавляет в конец нулевой признак.

  **Форма вызова [`mpack_expect_cstr`](../../docs/core_catalog/bindings/document.lm2#L4155):**

  ```lm2
  document\binary\mpack\mpack_expect_cstr(input_reader input_buf input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывает mpack_error_too_big, если недостаточно места для string и нулевого терминатора.
  Вызывает mpack_error_type, если значение не является string или содержит null terminator.

  </details>

  **Реализация C:** [mpack-expect.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-620)

  Источник: [mpack-expect.h:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1010) · [LMX adapter: document.lm2:4145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4145) · [mpack-expect.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1017) · [LMX adapter: document.lm2:4145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4145)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_091135d7919d9047).

  <a id="reading-method-capi_091135d7919d9047"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\mpack_expect_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L4478)

  Считывает string с заданным общим максимальным размером (включая место для нулевого терминатора), выделяет для нее память, проверяет, что в ней нет null terminator, и добавляет в конец нулевой терминатор. Вы принимаете на себя владение возвращенным pointer, если чтение прошло успешно.

  **Форма вызова [`mpack_expect_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L4478):**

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

  Источник: [mpack-expect.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1033) · [LMX adapter: document.lm2:4467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4467) · [mpack-expect.h:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1045) · [LMX adapter: document.lm2:4467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4467)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_41830da222113804).

  <a id="reading-method-capi_41830da222113804"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\mpack_expect_cstr_match`](../../docs/core_catalog/bindings/document.lm2#L3674)

  Считывает string, гарантируя, что она точно соответствует заданной string, завершающейся нулем.

  **Форма вызова [`mpack_expect_cstr_match`](../../docs/core_catalog/bindings/document.lm2#L3674):**

  ```lm2
  document\binary\mpack\mpack_expect_cstr_match(input_reader input_cstr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Помните, что в JSON карты не упорядочены. Не используйте это для ключей карты, если на карте нет только одного ключа!

  </details>

  **Реализация в заголовке:** [mpack-expect.h:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1079) · [LMX adapter: document.lm2:3667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3667)

  Источник: [mpack-expect.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1072) · [LMX adapter: document.lm2:3667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3667) · [mpack-expect.h:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1079) · [LMX adapter: document.lm2:3667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3667)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_0bd03dc4b30e7eec).

  <a id="reading-method-capi_0bd03dc4b30e7eec"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document\binary\mpack_expect_ext`](../../docs/core_catalog/bindings/document.lm2#L4279)

  Считывает начало BLOB-объекта расширения, возвращая его размер в byte и помещая type в `type.`.

  **Форма вызова [`mpack_expect_ext`](../../docs/core_catalog/bindings/document.lm2#L4279):**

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

  Источник: [mpack-expect.h:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1176) · [LMX adapter: document.lm2:4271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4271) · [mpack-expect.h:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1200) · [LMX adapter: document.lm2:4271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4271)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_a8726fbcbe222ffa).

  <a id="reading-method-capi_a8726fbcbe222ffa"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_ext_alloc`](../../docs/core_catalog/bindings/document.lm2#L4316)

  Считывает BLOB-объект расширения с заданным общим максимальным размером, выделяя для него storage и помещая type в `type.`.

  **Форма вызова [`mpack_expect_ext_alloc`](../../docs/core_catalog/bindings/document.lm2#L4316):**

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

  Источник: [mpack-expect.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1296) · [LMX adapter: document.lm2:4302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4302) · [mpack-expect.h:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1318) · [LMX adapter: document.lm2:4302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4302)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_4361cac24b2e205b).

  <a id="reading-method-capi_4361cac24b2e205b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_ext_buf`](../../docs/core_catalog/bindings/document.lm2#L4297)

  Считывает большой двоичный объект расширения в заданный buffer, возвращая его размер в byte и помещая type в `type.`.

  **Форма вызова [`mpack_expect_ext_buf`](../../docs/core_catalog/bindings/document.lm2#L4297):**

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

  Источник: [mpack-expect.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1270) · [LMX adapter: document.lm2:4284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4284) · [mpack-expect.h:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1292) · [LMX adapter: document.lm2:4284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4284)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_fc65c45bc0a16276).

  <a id="reading-method-capi_fc65c45bc0a16276"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_ext_max`](../../docs/core_catalog/bindings/document.lm2#L4347)

  Считывает начало BLOB-объекта расширения, выдает ошибку, если его длина не превышает заданного количества byte, и помещает type в `type.`.

  **Форма вызова [`mpack_expect_ext_max`](../../docs/core_catalog/bindings/document.lm2#L4347):**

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

  **Реализация в заголовке:** [mpack-expect.h:1228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1228) · [LMX adapter: document.lm2:4335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4335)

  Источник: [mpack-expect.h:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1202) · [LMX adapter: document.lm2:4335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4335) · [mpack-expect.h:1228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1228) · [LMX adapter: document.lm2:4335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4335)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_48979184e1fc201f).

  <a id="reading-method-capi_48979184e1fc201f"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_ext_size`](../../docs/core_catalog/bindings/document.lm2#L4331)

  Считывает начало BLOB-объекта расширения, выдает ошибку, если его длина не соответствует заданному количеству byte, и помещает type в `type.`.

  **Форма вызова [`mpack_expect_ext_size`](../../docs/core_catalog/bindings/document.lm2#L4331):**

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

  **Реализация в заголовке:** [mpack-expect.h:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1263) · [LMX adapter: document.lm2:4321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4321)

  Источник: [mpack-expect.h:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1237) · [LMX adapter: document.lm2:4321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4321) · [mpack-expect.h:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1263) · [LMX adapter: document.lm2:4321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4321)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_35c52940cbb864c7).

  <a id="reading-method-capi_35c52940cbb864c7"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

<a id="example-capi_d5ae757195ca7bc1"></a>
#### Пример на LMX · `QCBORDecode_GetNthTag`

Прочитаем байты CBOR `D9 03 E8 01` через `QCBORDecode_GetNext`. Последний байт задаёт число 1. Отдельно прочитаем первую метку этого значения.

```lm2
FirstTag:
    context :@document\binary\qcbor\QCBORDecodeContext
    const: item :@document\binary\qcbor\QCBORItem
    return: uint64_t
    run:
        index :uint32_t 0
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

- [`document\binary\QCBORDecode_EndCheck`](../../docs/core_catalog/bindings/document.lm2#L13902)

  Укажите, находится ли курсор в конце ввода.

  **Результат:** error code, возможно, указывающий на конец ввода.

  Это возвращает то же самое, что и QCBORDecode_GetError(), за исключением того, что @ref QCBOR_ERR_NO_MORE_ITEMS возвращается, если курсор отслеживания находится в конце входных byte CBOR (а не в конце введенного array или карты).

  **Форма вызова [`QCBORDecode_EndCheck`](../../docs/core_catalog/bindings/document.lm2#L13902):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EndCheck(input_pCtx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:3218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3218)

  Источник: [qcbor_decode.c:3214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3214) · [qcbor_decode.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1113) · [LMX adapter: document.lm2:13893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13893)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_68f759436cc20ed5).

  <a id="reading-method-capi_68f759436cc20ed5"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetAndResetError`](../../docs/core_catalog/bindings/document.lm2#L13921)

  Получите и сбросьте ошибку декодирования.

  **Результат:** Ошибка декодирования.

  Это возвращает то же, что и QCBORDecode_GetError(), а также сбрасывает состояние ошибки на `QCBOR_SUCCESS`.

  **Форма вызова [`QCBORDecode_GetAndResetError`](../../docs/core_catalog/bindings/document.lm2#L13921):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetAndResetError(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_decode.h:1662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1662) · [LMX adapter: document.lm2:13893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13893)

  Источник: [qcbor_decode.h:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1304) · [LMX adapter: document.lm2:13893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13893) · [qcbor_decode.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1314) · [LMX adapter: document.lm2:13893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13893)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_437e63fdca1688e8).

  <a id="reading-method-capi_437e63fdca1688e8"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetArray`](../../docs/core_catalog/bindings/document.lm2#L10453)

  Получите закодированные byte, составляющие array.

  **Форма вызова [`QCBORDecode_GetArray`](../../docs/core_catalog/bindings/document.lm2#L10453):**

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

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2291) · [LMX adapter: document.lm2:10442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10442)

  Источник: [qcbor_spiffy_decode.h:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-736) · [LMX adapter: document.lm2:10442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10442) · [qcbor_spiffy_decode.h:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-779) · [LMX adapter: document.lm2:10442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10442)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9fd894c50f7b67a4).

  <a id="reading-method-capi_9fd894c50f7b67a4"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetB64`](../../docs/core_catalog/bindings/document.lm2#L10884)

  Декодируйте следующий элемент как текст в кодировке base64.

  **Форма вызова [`QCBORDecode_GetB64`](../../docs/core_catalog/bindings/document.lm2#L10884):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64(input_pCtx input_uTagRequirement input_pB64Text)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_TYPE_BASE64.

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2817) · [LMX adapter: document.lm2:10871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10871)

  Источник: [qcbor_spiffy_decode.h:1751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1751) · [LMX adapter: document.lm2:10871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10871) · [qcbor_spiffy_decode.h:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1772) · [LMX adapter: document.lm2:10871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10871)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_48275e1d7760fb04).

  <a id="reading-method-capi_48275e1d7760fb04"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetB64URL`](../../docs/core_catalog/bindings/document.lm2#L10896)

  Декодируйте следующий элемент как текст в кодировке base64URL.

  **Форма вызова [`QCBORDecode_GetB64URL`](../../docs/core_catalog/bindings/document.lm2#L10896):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64URL(input_pCtx input_uTagRequirement input_pB64Text)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_TYPE_BASE64URL.

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2864) · [LMX adapter: document.lm2:10871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10871)

  Источник: [qcbor_spiffy_decode.h:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1788) · [LMX adapter: document.lm2:10871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10871) · [qcbor_spiffy_decode.h:1809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1809) · [LMX adapter: document.lm2:10871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10871)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8ec51c10b8f23db6).

  <a id="reading-method-capi_8ec51c10b8f23db6"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetError`](../../docs/core_catalog/bindings/document.lm2#L13936)

  Получите ошибку декодирования.

  **Результат:** Ошибка декодирования.

  См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

  Возвращает отслеживаемый код внутренней ошибки. Все function декодирования устанавливают внутреннюю ошибку, кроме QCBORDecode_GetNext() и QCBORDecode_PeekNext().

  Для многих протоколов необходимо только проверить код возврата из QCBORDecode_Finish() в конце всего декодирования.  Нет необходимости звонить по этому поводу.

  Для некоторых протоколов последовательность декодирования зависит от type, значений или меток элементов данных. Если это так, его необходимо вызвать перед использованием декодированных значений, чтобы знать, что декодирование прошло успешно и type, значение и метка действительны.

  Некоторые ошибки, такие как переполнение integer преобразования, format string даты, могут не влиять на поток протокола. Декодер протокола, возможно, захочет продолжить работу, даже если они возникнут. В этом случае QCBORDecode_GetAndResetError() может быть вызван после получения этих элементов данных.

  **Форма вызова [`QCBORDecode_GetError`](../../docs/core_catalog/bindings/document.lm2#L13936):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetError(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_decode.h:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1656) · [LMX adapter: document.lm2:13893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13893)

  Источник: [qcbor_decode.h:1273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1273) · [LMX adapter: document.lm2:13893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13893) · [qcbor_decode.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1301) · [LMX adapter: document.lm2:13893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13893)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d98dfc818f786412).

  <a id="reading-method-capi_d98dfc818f786412"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetMap`](../../docs/core_catalog/bindings/document.lm2#L10462)

  Получите byte, составляющие карту.

  **Форма вызова [`QCBORDecode_GetMap`](../../docs/core_catalog/bindings/document.lm2#L10462):**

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

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2338) · [LMX adapter: document.lm2:10442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10442)

  Источник: [qcbor_spiffy_decode.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-881) · [LMX adapter: document.lm2:10442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10442) · [qcbor_spiffy_decode.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-925) · [LMX adapter: document.lm2:10442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10442)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3033a66d80253bbf).

  <a id="reading-method-capi_3033a66d80253bbf"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\QCBORDecode_GetRegex`](../../docs/core_catalog/bindings/document.lm2#L10970)

  Декодируйте следующий элемент как регулярное выражение.

  **Форма вызова [`QCBORDecode_GetRegex`](../../docs/core_catalog/bindings/document.lm2#L10970):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetRegex(input_pCtx input_uTagRequirement input_pRegex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_TYPE_REGEX.

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2912) · [LMX adapter: document.lm2:10958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10958)

  Источник: [qcbor_spiffy_decode.h:1825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1825) · [LMX adapter: document.lm2:10958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10958) · [qcbor_spiffy_decode.h:1844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1844) · [LMX adapter: document.lm2:10958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10958)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9032818cd0eabe55).

  <a id="reading-method-capi_9032818cd0eabe55"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_Init`](../../docs/core_catalog/bindings/document.lm2#L9168)

  Инициализируйте context декодера CBOR.

  **Форма вызова [`QCBORDecode_Init`](../../docs/core_catalog/bindings/document.lm2#L9168):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Init(input_pCtx input_EncodedCBOR input_nMode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function, см. заголовочный файл.

  </details>

  **Реализация C:** [qcbor_decode.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-656)

  Источник: [qcbor_decode.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-652) · [qcbor_decode.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-666) · [LMX adapter: document.lm2:9147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9147)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_65483e9b2ce7864a).

  <a id="reading-method-capi_65483e9b2ce7864a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_IsNotWellFormedError`](../../docs/core_catalog/bindings/document.lm2#L8672)

  Указывает ли ошибка на неправильно сформированный CBOR.

  **Результат:** `true`, если error code указывает на неправильный формат CBOR.

  **Форма вызова [`QCBORDecode_IsNotWellFormedError`](../../docs/core_catalog/bindings/document.lm2#L8672):**

  ```lm2
  document\binary\qcbor\QCBORDecode_IsNotWellFormedError(input_uErr)
  ```

  **Реализация в заголовке:** [qcbor_decode.h:1670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1670) · [LMX adapter: document.lm2:8665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8665)

  Источник: [qcbor_decode.h:1317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1317) · [LMX adapter: document.lm2:8665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8665) · [qcbor_decode.h:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1324) · [LMX adapter: document.lm2:8665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8665)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f90a71f4dabd3f9b).

  <a id="reading-method-capi_f90a71f4dabd3f9b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_IsUnrecoverableError`](../../docs/core_catalog/bindings/document.lm2#L8685)

  Устранима ли ошибка декодирования.

  **Результат:** `true`, если error code указывает на неустранимую ошибку.

  Если ошибка неустранима, дальнейшее декодирование ввода невозможно.  CBOR — это компактный format, практически не имеющий избыточности, поэтому такие ошибки, как неправильная длина или количество array, невозможно исправить. Неустранимые ошибки также возникают при обнаружении ограничений реализации, таких как ограничение на вложенность array и карт.
  Когда встроенное декодирование тега, такого как дата эпохи, обнаруживает ошибку, например элемент данных неожиданного type, это также является неисправимой ошибкой, поскольку внутреннее декодирование не пытается декодировать все в теге.

  Неустранимые ошибки – это совокупность ошибок в

  **Форма вызова [`QCBORDecode_IsUnrecoverableError`](../../docs/core_catalog/bindings/document.lm2#L8685):**

  ```lm2
  document\binary\qcbor\QCBORDecode_IsUnrecoverableError(input_uErr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBORError.

  </details>

  **Реализация в заголовке:** [qcbor_decode.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1681) · [LMX adapter: document.lm2:8665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8665)

  Источник: [qcbor_decode.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1327) · [LMX adapter: document.lm2:8665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8665) · [qcbor_decode.h:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1347) · [LMX adapter: document.lm2:8665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8665)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7a39bb14e002db6a).

  <a id="reading-method-capi_7a39bb14e002db6a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_Private_GetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L10866)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L10866):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetArrayOrMap(input_pCtx input_uType input_pItem input_pEncodedCBOR)
  ```

  **Реализация C:** [qcbor_decode.c:3637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3637)

  Источник: [qcbor_spiffy_decode.h:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2274) · [LMX adapter: document.lm2:10855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10855) · [qcbor_spiffy_decode.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2276) · [LMX adapter: document.lm2:10855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10855)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_56d2907f64f7d6f7).

  <a id="reading-method-capi_56d2907f64f7d6f7"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document\binary\QCBORDecode_Private_SearchAndGetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L10412)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_SearchAndGetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L10412):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_SearchAndGetArrayOrMap(input_pCtx input_pTarget input_pItem input_pEncodedCBOR)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получастный. Получите pointer, длину и количество элементов array или карты.

  </details>

  **Реализация C:** [qcbor_decode.c:3736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3736)

  Источник: [qcbor_decode.c:3725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3725) · [qcbor_spiffy_decode.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2282) · [LMX adapter: document.lm2:10401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10401)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8203417f995bc9ca).

  <a id="reading-method-capi_8203417f995bc9ca"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document\binary\QCBORDecode_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L13948)

  Получите некодированный input buffer.

  **Результат:** Входные данные, переданные в функцию QCBORDecode_Init().

  Простой удобный method, если будет полезно вернуть исходный ввод.

  **Форма вызова [`QCBORDecode_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L13948):**

  ```lm2
  document\binary\qcbor\QCBORDecode_RetrieveUndecodedInput(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_decode.h:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1650) · [LMX adapter: document.lm2:13940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13940)

  Источник: [qcbor_decode.h:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1260) · [LMX adapter: document.lm2:13940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13940) · [qcbor_decode.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1270) · [LMX adapter: document.lm2:13940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13940)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_76ff5b7be265bff9).

  <a id="reading-method-capi_76ff5b7be265bff9"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_Rewind`](../../docs/core_catalog/bindings/document.lm2#L14017)

  Сбросьте курсор обхода в начало карты, array, байтовой string, завернутой в CBOR, или в начало ввода.

  **Форма вызова [`QCBORDecode_Rewind`](../../docs/core_catalog/bindings/document.lm2#L14017):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Rewind(input_pCtx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:3263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3263)

  Источник: [qcbor_decode.c:3259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3259) · [qcbor_spiffy_decode.h:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-942) · [LMX adapter: document.lm2:13966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13966)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ccbcbd1666b2789f).

  <a id="reading-method-capi_ccbcbd1666b2789f"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_SetError`](../../docs/core_catalog/bindings/document.lm2#L9104)

  Вручную установите условие ошибки или установите определяемую пользователем ошибку.

  **Форма вызова [`QCBORDecode_SetError`](../../docs/core_catalog/bindings/document.lm2#L9104):**

  ```lm2
  document\binary\qcbor\QCBORDecode_SetError(input_pCtx input_uError)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ERR_LAST_USER_DEFINED, но OK также устанавливает error code, определенные QCBOR.

  </details>

  **Реализация в заголовке:** [qcbor_decode.h:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1693) · [LMX adapter: document.lm2:9092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9092)

  Источник: [qcbor_decode.h:1350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1350) · [LMX adapter: document.lm2:9092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9092) · [qcbor_decode.h:1371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1371) · [LMX adapter: document.lm2:9092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9092)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d11ccf369440d35e).

  <a id="reading-method-capi_d11ccf369440d35e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_SetMemPool`](../../docs/core_catalog/bindings/document.lm2#L9200)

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

  **Форма вызова [`QCBORDecode_SetMemPool`](../../docs/core_catalog/bindings/document.lm2#L9200):**

  ```lm2
  document\binary\qcbor\QCBORDecode_SetMemPool(input_pCtx input_MemPool input_bAllStrings)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:3105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3105)

  Источник: [qcbor_decode.c:3101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3101) · [qcbor_decode.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-707) · [LMX adapter: document.lm2:9173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9173)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d264ed79f438c7c1).

  <a id="reading-method-capi_d264ed79f438c7c1"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_SetUpAllocator`](../../docs/core_catalog/bindings/document.lm2#L9127)

  Устанавливает собственный allocator string для string неопределенной длины.

  **Форма вызова [`QCBORDecode_SetUpAllocator`](../../docs/core_catalog/bindings/document.lm2#L9127):**

  ```lm2
  document\binary\qcbor\QCBORDecode_SetUpAllocator(input_pCtx input_pfAllocateFunction input_pAllocateContext input_bAllStrings)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBORDecode_MakeMallocStringAllocator(). Он вернет function и pointer, которые можно указать здесь как `pAllocatorFunction` и `pAllocatorContext.`. Он использует стандарт `malloc`(), поэтому `free`() необходимо вызывать для всех string, отмеченных `uDataAlloc` @c == `1` или uLabelAlloc @c == `1` в `QCBORItem`. Обратите внимание, что это находится в отдельном репозитории GitHub.

  Открытая function, см. заголовочный файл.

  </details>

  **Реализация C:** [qcbor_decode.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-680)

  Источник: [qcbor_decode.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-676) · [qcbor_decode.h:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-759) · [LMX adapter: document.lm2:9109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9109)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_825025ca7b5c0f11).

  <a id="reading-method-capi_825025ca7b5c0f11"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_Tell`](../../docs/core_catalog/bindings/document.lm2#L13962)

  Получите текущее offset курсора перемещения во входных данных CBOR.

  **Результат:** offset курсора перемещения или `UINT32_MAX.`

  Возвращаемая позиция всегда является началом следующего элемента, который будет декодирован с помощью QCBORDecode_VGetNext(). Возвращенный курсор может находиться в конце ввода, и в этом случае следующий вызов QCBORDecode_VGetNext() приведет к @ref QCBOR_ERR_NO_MORE_ITEMS. См. также QCBORDecode_AtEnd().

  Если декодер находится в состоянии ошибки предыдущего декодирования,

  **Форма вызова [`QCBORDecode_Tell`](../../docs/core_catalog/bindings/document.lm2#L13962):**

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

  **Реализация в заголовке:** [qcbor_decode.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1639) · [LMX adapter: document.lm2:13952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13952)

  Источник: [qcbor_decode.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1067) · [LMX adapter: document.lm2:13952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13952) · [qcbor_decode.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1110) · [LMX adapter: document.lm2:13952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13952)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_41e3bf8a693424ba).

  <a id="reading-method-capi_41e3bf8a693424ba"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\UsefulInputBuf_GetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L14266)

  Получает длину input buffer.

  **Результат:** Длина input buffer.

  Возвращает длину input buffer, установленную с помощью UsefulInputBuf_Init() или UsefulInputBuf_SetBufferLength().

  **Форма вызова [`UsefulInputBuf_GetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L14266):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetBufferLength(input_pUInBuf)
  ```

  <a id="worked-capi_1c6121a2b0dd5203"></a>
  **Пример на LMX · `UsefulInputBuf_GetBufferLength`**

  Сравним результат `UsefulInputBuf_GetBufferLength` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t document\binary\qcbor\UsefulInputBuf_GetBufferLength(pUInBuf)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [UsefulBuf.h:2303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2303) · [LMX adapter: document.lm2:14251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14251)

  Источник: [UsefulBuf.h:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1729) · [LMX adapter: document.lm2:14251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14251) · [UsefulBuf.h:1739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1739) · [LMX adapter: document.lm2:14251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14251)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1c6121a2b0dd5203).

  <a id="reading-method-capi_1c6121a2b0dd5203"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\UsefulInputBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L14247)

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

  **Форма вызова [`UsefulInputBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L14247):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetError(input_pUInBuf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL, если было введено состояние ошибки. (Остальные не могут оставаться в стороне, поскольку не возвращают явно выраженное значение ошибки.)

  </details>

  **Реализация в заголовке:** [UsefulBuf.h:2544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2544) · [LMX adapter: document.lm2:14233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14233)

  Источник: [UsefulBuf.h:1697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1697) · [LMX adapter: document.lm2:14233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14233) · [UsefulBuf.h:1726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1726) · [LMX adapter: document.lm2:14233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14233)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2d0dbd661db758ed).

  <a id="reading-method-capi_2d0dbd661db758ed"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\UsefulInputBuf_GetUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13480)

  Получите `UsefulBuf` из input buffer.

  **Результат:** `UsefulBufC` с указанием PTR и длины потребляемых byte.

  При этом используются byte `uNum` из input buffer и возвращается pointer и длина для них в виде `UsefulBufC`. Возвращаемая длина всегда будет равна `uNum.`. Курсор положения перемещается вперед на

  **Форма вызова [`UsefulInputBuf_GetUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13480):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetUsefulBuf(input_pUInBuf input_uNum)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  uNum byte.

  Если во input buffer нет byte `uNum`, будет возвращен @ref NULLUsefulBufC и будет введено состояние ошибки.

  </details>

  **Реализация в заголовке:** [UsefulBuf.h:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2363) · [LMX adapter: document.lm2:13469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13469)

  Источник: [UsefulBuf.h:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1579) · [LMX adapter: document.lm2:13469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13469) · [UsefulBuf.h:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1595) · [LMX adapter: document.lm2:13469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13469)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6e946bb768439007).

  <a id="reading-method-capi_6e946bb768439007"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\UsefulInputBuf_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L14205)

  Получите некодированный input buffer.

  **Результат:** Входные данные, переданные в функцию UsefulInputBuf_Init().

  Простой удобный method, если будет полезно вернуть исходный ввод.

  **Форма вызова [`UsefulInputBuf_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L14205):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_RetrieveUndecodedInput(input_pUInBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2555) · [LMX adapter: document.lm2:14197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14197)

  Источник: [UsefulBuf.h:1767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1767) · [LMX adapter: document.lm2:14197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14197) · [UsefulBuf.h:1776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1776) · [LMX adapter: document.lm2:14197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14197)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_eaf8b62e34182793).

  <a id="reading-method-capi_eaf8b62e34182793"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\UsefulOutBuf_GetEndPosition`](../../docs/core_catalog/bindings/document.lm2#L14405)

  Возвращает позицию конца данных в `UsefulOutBuf`.

  **Результат:** положение конца данных.

  На только что инициализированном `UsefulOutBuf` без добавления данных это вернет 0. После добавления byte 10 он вернет 10 и так далее.

  Как правило, в большинстве случаев использования @ref UsefulOutBuf нет необходимости вызывать этот метод.

  **Форма вызова [`UsefulOutBuf_GetEndPosition`](../../docs/core_catalog/bindings/document.lm2#L14405):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_GetEndPosition(input_pUOutBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1985) · [LMX adapter: document.lm2:14396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14396)

  Источник: [UsefulBuf.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-925) · [LMX adapter: document.lm2:14396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14396) · [UsefulBuf.h:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-939) · [LMX adapter: document.lm2:14396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14396)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3013db0c49bfb591).

  <a id="reading-method-capi_3013db0c49bfb591"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\UsefulOutBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L14384)

  Возвращает текущий статус ошибки.

  **Результат:** 0, если все ошибки OK, 1 on.

  Это возвращает статус ошибки с момента вызова UsefulOutBuf_Reset() или UsefulOutBuf_Init().  Как только `UsefulOutBuf` перейдет в состояние ошибки, оно останется до тех пор, пока не будет вызвана одна из этих function.

  Возможные состояния ошибки:
  - byte, которые нужно вставить, не поместятся
  - точка вставки находится за пределами buffer или прошлые допустимые данные
  - текущая позиция находится за пределами buffer (вероятно, повреждена или не инициализирована)
  - обнаружить повреждение/неинициализацию по неверному магическому номеру

  **Форма вызова [`UsefulOutBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L14384):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_GetError(input_pUOutBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2242) · [LMX adapter: document.lm2:14366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14366)

  Источник: [UsefulBuf.h:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1251) · [LMX adapter: document.lm2:14366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14366) · [UsefulBuf.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1269) · [LMX adapter: document.lm2:14366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14366)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3e8da9021385465d).

  <a id="reading-method-capi_3e8da9021385465d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\UsefulOutBuf_GetOutPlace`](../../docs/core_catalog/bindings/document.lm2#L14343)

  Возвращает pointer и длину output buffer, который еще не используется.

  **Результат:** pointer и длина output buffer не используются.

  Это escape-последовательность, позволяющая вызывающей стороне писать непосредственно в output buffer без каких-либо проверок. Это не меняет output buffer или состояние. Он просто возвращает pointer и длину оставшихся byte.

  Это полезно, чтобы избежать добавления всех byte в непрерывный buffer. Его использование позволяет сэкономить memory. Хорошим примером является реализация шифрования COSE, где выходные данные симметричного шифра могут поступать непосредственно в output buffer, а не в промежуточный buffer.

  См. UsefulOutBuf_Advance(), который используется, чтобы сообщить UsefulOutBuf, сколько было записано.

  Внимание: это обходит безопасность buffer, обеспечиваемую UsefulOutBuf!

  **Форма вызова [`UsefulOutBuf_GetOutPlace`](../../docs/core_catalog/bindings/document.lm2#L14343):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_GetOutPlace(input_pUOutBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2266) · [LMX adapter: document.lm2:14330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14330)

  Источник: [UsefulBuf.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1314) · [LMX adapter: document.lm2:14330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14330) · [UsefulBuf.h:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1340) · [LMX adapter: document.lm2:14330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14330)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_10d674f84e16eeaa).

  <a id="reading-method-capi_10d674f84e16eeaa"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\base64_decode`](../../docs/core_catalog/bindings/document.lm2#L585)

  Декодировать string в обычный текст

  **Результат:** длина простой текстовой string

  **Форма вызова [`apr_base64_decode`](../../docs/core_catalog/bindings/document.lm2#L585):**

  ```lm2
  document\binary\apr_util\base64_decode(input_plain_dst input_coded_src)
  ```

  **Реализация C:** [apr_base64.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-145)

  Источник: [apr_base64.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-91) · [LMX adapter: document.lm2:576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-576) · [apr_base64.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-97) · [LMX adapter: document.lm2:576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-576)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_a9549b41b334e9a4).

  <a id="reading-method-capi_a9549b41b334e9a4"></a>

  [По теме: Как Base64 переносит binary data через текстовый канал](../read.html?doc=html/reading/base64.ru.md&lang=ru)

- [`document\binary\base64_decode_len`](../../docs/core_catalog/bindings/document.lm2#L559)

  Определите максимальную длину buffer, необходимую для декодирования простой текстовой string с учетом закодированной string.

  **Результат:** максимальная требуемая длина buffer для простой текстовой string

  **Форма вызова [`apr_base64_decode_len`](../../docs/core_catalog/bindings/document.lm2#L559):**

  ```lm2
  document\binary\apr_util\base64_decode_len(input_coded_src)
  ```

  **Реализация C:** [apr_base64.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-132)

  Источник: [apr_base64.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-83) · [LMX adapter: document.lm2:552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-552) · [apr_base64.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-89) · [LMX adapter: document.lm2:552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-552)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_00006c3595fd9839).

  <a id="reading-method-capi_00006c3595fd9839"></a>

  [По теме: Как Base64 переносит binary data через текстовый канал](../read.html?doc=html/reading/base64.ru.md&lang=ru)

- [`document\binary\cbor_parser_init_reader`](../../docs/core_catalog/bindings/document.lm2#L16136)

  **Форма вызова [`cbor_parser_init_reader`](../../docs/core_catalog/bindings/document.lm2#L16136):**

  ```lm2
  document\binary\tinycbor\cbor_parser_init_reader(input_ops input_parser input_it input_token)
  ```

  **Реализация C:** [cborparser.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-348)

  Источник: [cbor.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-356) · [LMX adapter: document.lm2:16123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16123)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_f644a2459f438ebc).

  <a id="reading-method-capi_f644a2459f438ebc"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cbor_value_get_array_length`](../../docs/core_catalog/bindings/document.lm2#L16044)

  **Форма вызова [`cbor_value_get_array_length`](../../docs/core_catalog/bindings/document.lm2#L16044):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_array_length(input_value input_length)
  ```

  **Реализация в заголовке:** [cbor.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-570) · [LMX adapter: document.lm2:16028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16028)

  Источник: [cbor.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-570) · [LMX adapter: document.lm2:16028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16028)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_f3637be11f866796).

  <a id="reading-method-capi_f3637be11f866796"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document\binary\cbor_value_get_map_length`](../../docs/core_catalog/bindings/document.lm2#L16050)

  **Форма вызова [`cbor_value_get_map_length`](../../docs/core_catalog/bindings/document.lm2#L16050):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_map_length(input_value input_length)
  ```

  **Реализация в заголовке:** [cbor.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-583) · [LMX adapter: document.lm2:16028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16028)

  Источник: [cbor.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-583) · [LMX adapter: document.lm2:16028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16028)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_8136ee58bd80c5ba).

  <a id="reading-method-capi_8136ee58bd80c5ba"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\cbor_value_get_type`](../../docs/core_catalog/bindings/document.lm2#L16254)

  **Форма вызова [`cbor_value_get_type`](../../docs/core_catalog/bindings/document.lm2#L16254):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_type(input_value)
  ```

  **Реализация в заголовке:** [cbor.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-381) · [LMX adapter: document.lm2:16249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16249)

  Источник: [cbor.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-381) · [LMX adapter: document.lm2:16249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16249)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_e5c03f8959c5fb01).

  <a id="reading-method-capi_e5c03f8959c5fb01"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_char`](../../docs/core_catalog/bindings/document.lm2#L1414)

  Считывает integer со знаком, которое помещается в число char со знаком.

  **Форма вызова [`cmp_read_char`](../../docs/core_catalog/bindings/document.lm2#L1414):**

  ```lm2
  document\binary\cmp\cmp_read_char(input_ctx input_c)
  ```

  **Реализация C:** [cmp.c:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1862)

  Источник: [cmp.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-246) · [LMX adapter: document.lm2:1404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1404) · [cmp.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-247) · [LMX adapter: document.lm2:1404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1404)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_10dc3be6cc15a17a).

  <a id="reading-method-capi_10dc3be6cc15a17a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_long`](../../docs/core_catalog/bindings/document.lm2#L1386)

  Считывает integer со знаком, которое помещается внутри длинного числа со знаком.

  **Форма вызова [`cmp_read_long`](../../docs/core_catalog/bindings/document.lm2#L1386):**

  ```lm2
  document\binary\cmp\cmp_read_long(input_ctx input_d)
  ```

  **Реализация C:** [cmp.c:1958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1958)

  Источник: [cmp.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-255) · [LMX adapter: document.lm2:1367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1367) · [cmp.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-256) · [LMX adapter: document.lm2:1367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1367)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_66826444ede93677).

  <a id="reading-method-capi_66826444ede93677"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_nfix`](../../docs/core_catalog/bindings/document.lm2#L1422)

  **Форма вызова [`cmp_read_nfix`](../../docs/core_catalog/bindings/document.lm2#L1422):**

  ```lm2
  document\binary\cmp\cmp_read_nfix(input_ctx input_c)
  ```

  **Реализация C:** [cmp.c:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1770)

  Источник: [cmp.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-468) · [LMX adapter: document.lm2:1404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1404)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_8f813f73ae5de48f).

  <a id="reading-method-capi_8f813f73ae5de48f"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_object`](../../docs/core_catalog/bindings/document.lm2#L1188)

  Считывает object из бэкэнда

  **Форма вызова [`cmp_read_object`](../../docs/core_catalog/bindings/document.lm2#L1188):**

  ```lm2
  document\binary\cmp\cmp_read_object(input_ctx input_obj)
  ```

  **Реализация C:** [cmp.c:2701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2701)

  Источник: [cmp.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-323) · [LMX adapter: document.lm2:1179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1179) · [cmp.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-324) · [LMX adapter: document.lm2:1179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1179)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_a9b0ed096c10b257).

  <a id="reading-method-capi_a9b0ed096c10b257"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_pfix`](../../docs/core_catalog/bindings/document.lm2#L1806)

  **Форма вызова [`cmp_read_pfix`](../../docs/core_catalog/bindings/document.lm2#L1806):**

  ```lm2
  document\binary\cmp\cmp_read_pfix(input_ctx input_c)
  ```

  **Реализация C:** [cmp.c:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1755)

  Источник: [cmp.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-467) · [LMX adapter: document.lm2:1797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1797)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_cec189b9f883e14b).

  <a id="reading-method-capi_cec189b9f883e14b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_sfix`](../../docs/core_catalog/bindings/document.lm2#L1438)

  **Форма вызова [`cmp_read_sfix`](../../docs/core_catalog/bindings/document.lm2#L1438):**

  ```lm2
  document\binary\cmp\cmp_read_sfix(input_ctx input_c)
  ```

  **Реализация C:** [cmp.c:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1785)

  Источник: [cmp.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-470) · [LMX adapter: document.lm2:1404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1404)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_9f5da3766fb9eceb).

  <a id="reading-method-capi_9f5da3766fb9eceb"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_short`](../../docs/core_catalog/bindings/document.lm2#L1339)

  Считывает integer со знаком, которое помещается внутри короткого числа со знаком.

  **Форма вызова [`cmp_read_short`](../../docs/core_catalog/bindings/document.lm2#L1339):**

  ```lm2
  document\binary\cmp\cmp_read_short(input_ctx input_s)
  ```

  **Реализация C:** [cmp.c:1888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1888)

  Источник: [cmp.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-249) · [LMX adapter: document.lm2:1321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1321) · [cmp.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-250) · [LMX adapter: document.lm2:1321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1321)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_d523b9e2044b9340).

  <a id="reading-method-capi_d523b9e2044b9340"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_uchar`](../../docs/core_catalog/bindings/document.lm2#L1823)

  Считывает unsigned integer, которое помещается в unsigned char.

  **Форма вызова [`cmp_read_uchar`](../../docs/core_catalog/bindings/document.lm2#L1823):**

  ```lm2
  document\binary\cmp\cmp_read_uchar(input_ctx input_c)
  ```

  **Реализация C:** [cmp.c:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2070)

  Источник: [cmp.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-261) · [LMX adapter: document.lm2:1797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1797) · [cmp.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-262) · [LMX adapter: document.lm2:1797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1797)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_92e1efb8f0fc47e9).

  <a id="reading-method-capi_92e1efb8f0fc47e9"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_ufix`](../../docs/core_catalog/bindings/document.lm2#L1831)

  **Форма вызова [`cmp_read_ufix`](../../docs/core_catalog/bindings/document.lm2#L1831):**

  ```lm2
  document\binary\cmp\cmp_read_ufix(input_ctx input_c)
  ```

  **Реализация C:** [cmp.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2006)

  Источник: [cmp.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-476) · [LMX adapter: document.lm2:1797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1797)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_c857101430b93cef).

  <a id="reading-method-capi_c857101430b93cef"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_ulong`](../../docs/core_catalog/bindings/document.lm2#L1778)

  Считывает unsigned integer, которое помещается внутри unsigned длинного числа.

  **Форма вызова [`cmp_read_ulong`](../../docs/core_catalog/bindings/document.lm2#L1778):**

  ```lm2
  document\binary\cmp\cmp_read_ulong(input_ctx input_u)
  ```

  **Реализация C:** [cmp.c:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2175)

  Источник: [cmp.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-270) · [LMX adapter: document.lm2:1759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1759) · [cmp.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-271) · [LMX adapter: document.lm2:1759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1759)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_ce937626b4f2408a).

  <a id="reading-method-capi_ce937626b4f2408a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\cmp_read_ushort`](../../docs/core_catalog/bindings/document.lm2#L1681)

  Считывает unsigned integer, которое помещается внутри unsigned короткого числа.

  **Форма вызова [`cmp_read_ushort`](../../docs/core_catalog/bindings/document.lm2#L1681):**

  ```lm2
  document\binary\cmp\cmp_read_ushort(input_ctx input_s)
  ```

  **Реализация C:** [cmp.c:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2096)

  Источник: [cmp.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-264) · [LMX adapter: document.lm2:1663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1663) · [cmp.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-265) · [LMX adapter: document.lm2:1663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1663)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_3565f87b8344c943).

  <a id="reading-method-capi_3565f87b8344c943"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_discard`](../../docs/core_catalog/bindings/document.lm2#L6428)

  Считывает и отбрасывает следующий object. Это также прочитает и отбросит все содержащиеся данные, если это составной type.

  **Форма вызова [`mpack_discard`](../../docs/core_catalog/bindings/document.lm2#L6428):**

  ```lm2
  document\binary\mpack\mpack_discard(input_reader)
  ```

  **Реализация C:** [mpack-reader.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-991)

  Источник: [mpack-reader.h:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-813) · [LMX adapter: document.lm2:6422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6422) · [mpack-reader.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-817) · [LMX adapter: document.lm2:6422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6422)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_46747a9af8028c51).

  <a id="reading-method-capi_46747a9af8028c51"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_done_array`](../../docs/core_catalog/bindings/document.lm2#L6434)

  Завершает чтение array.

  **Форма вызова [`mpack_done_array`](../../docs/core_catalog/bindings/document.lm2#L6434):**

  ```lm2
  document\binary\mpack\mpack_done_array(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это будет отслеживать чтения, чтобы гарантировать, что будет прочитано правильное количество элементов.

  </details>

  **Реализация в заголовке:** [mpack-reader.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-761) · [LMX adapter: document.lm2:6422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6422)

  Источник: [mpack-reader.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-756) · [LMX adapter: document.lm2:6422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6422) · [mpack-reader.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-761) · [LMX adapter: document.lm2:6422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6422)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_b5547c56cca24bd5).

  <a id="reading-method-capi_b5547c56cca24bd5"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document\binary\mpack_done_map`](../../docs/core_catalog/bindings/document.lm2#L6452)

  mpack_done_map(mpack_reader_t* читатель)

  **Форма вызова [`mpack_done_map`](../../docs/core_catalog/bindings/document.lm2#L6452):**

  ```lm2
  document\binary\mpack\mpack_done_map(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Заканчивает чтение карты.

  Это будет отслеживать чтения, чтобы гарантировать, что будет прочитано правильное количество элементов.

  </details>

  **Реализация в заголовке:** [mpack-reader.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-772) · [LMX adapter: document.lm2:6422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6422)

  Источник: [mpack-reader.h:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-765) · [LMX adapter: document.lm2:6422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6422) · [mpack-reader.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-772) · [LMX adapter: document.lm2:6422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6422)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_aa81a29cab74ad25).

  <a id="reading-method-capi_aa81a29cab74ad25"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document\binary\mpack_done_type`](../../docs/core_catalog/bindings/document.lm2#L4059)

  Завершает чтение данного type.

  **Форма вызова [`mpack_done_type`](../../docs/core_catalog/bindings/document.lm2#L4059):**

  ```lm2
  document\binary\mpack\mpack_done_type(input_reader input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это будет отслеживать операции чтения, чтобы гарантировать, что будет прочитано правильное количество элементов или byte.

  </details>

  **Реализация C:** [mpack-reader.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-1082)

  **Реализация в заголовке:** [mpack-reader.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-750) · [LMX adapter: document.lm2:4052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4052)

  Источник: [mpack-reader.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-742) · [LMX adapter: document.lm2:4052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4052) · [mpack-reader.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-748) · [LMX adapter: document.lm2:4052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4052)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_90826e0023519bcc).

  <a id="reading-method-capi_90826e0023519bcc"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_enum`](../../docs/core_catalog/bindings/document.lm2#L3726)

  Ожидает string, соответствующую одной из string в данном array, и возвращает index array.

  **Результат:** index совпавшей string или `count` в случае ошибки.

  **Пример из документации:**

  ```c
  typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
  const char* fruits[] = {"apple", "banana", "orange"};

  fruit_t fruit = (fruit_t)mpack_expect_enum(reader, fruits, COUNT);
  ```

  **Форма вызова [`mpack_expect_enum`](../../docs/core_catalog/bindings/document.lm2#L3726):**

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

  Источник: [mpack-expect.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1349) · [LMX adapter: document.lm2:3715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3715) · [mpack-expect.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1381) · [LMX adapter: document.lm2:3715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3715)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_a7aff0bee924c185).

  <a id="reading-method-capi_a7aff0bee924c185"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L3736)

  Ожидает string, соответствующую одной из string в данном array, возвращая index array или `count`, если ни одна string не соответствует.

  **Результат:** index совпавшей string или `count`, если он не совпадает или возникла ошибка.

  **Пример из документации:**

  ```c
  typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
  const char* fruits[] = {"apple", "banana", "orange"};

  fruit_t fruit = (fruit_t)mpack_expect_enum_optional(reader, fruits, COUNT);
  ```

  **Форма вызова [`mpack_expect_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L3736):**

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

  Источник: [mpack-expect.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1383) · [LMX adapter: document.lm2:3715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3715) · [mpack-expect.h:1416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1416) · [LMX adapter: document.lm2:3715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3715)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d666452d7ad60b87).

  <a id="reading-method-capi_d666452d7ad60b87"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_false`](../../docs/core_catalog/bindings/document.lm2#L6464)

  Считывает boolean значение, повышая `mpack_error_type`, если его значение не `false.`.

  **Форма вызова [`mpack_expect_false`](../../docs/core_catalog/bindings/document.lm2#L6464):**

  ```lm2
  document\binary\mpack\mpack_expect_false(input_reader)
  ```

  **Реализация C:** [mpack-expect.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-339)

  Источник: [mpack-expect.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-592) · [LMX adapter: document.lm2:6422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6422) · [mpack-expect.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-595) · [LMX adapter: document.lm2:6422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6422)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_1463c23e7fbfb69b).

  <a id="reading-method-capi_1463c23e7fbfb69b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_i16`](../../docs/core_catalog/bindings/document.lm2#L6223)

  Считывает 16-битное integer со знаком.

  **Форма вызова [`mpack_expect_i16`](../../docs/core_catalog/bindings/document.lm2#L6223):**

  ```lm2
  document\binary\mpack\mpack_expect_i16(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 16 со знаком int.

  Возвращает ноль в случае возникновения ошибки.

  </details>

  **Реализация C:** [mpack-expect.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-140)

  Источник: [mpack-expect.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-119) · [LMX adapter: document.lm2:6217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6217) · [mpack-expect.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-127) · [LMX adapter: document.lm2:6217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6217)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_a3a6feee3452cf2c).

  <a id="reading-method-capi_a3a6feee3452cf2c"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_i16_max`](../../docs/core_catalog/bindings/document.lm2#L3834)

  Считывает 16-битное integer со знаком, гарантируя, что оно равно как минимум нулю и максимум `max_value.`.

  **Форма вызова [`mpack_expect_i16_max`](../../docs/core_catalog/bindings/document.lm2#L3834):**

  ```lm2
  document\binary\mpack\mpack_expect_i16_max(input_reader input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 16 со знаком int.

  Возвращает 0 в случае возникновения ошибки.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-418) · [LMX adapter: document.lm2:3826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3826)

  Источник: [mpack-expect.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-409) · [LMX adapter: document.lm2:3826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3826) · [mpack-expect.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-418) · [LMX adapter: document.lm2:3826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3826)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_87e689fb634e9887).

  <a id="reading-method-capi_87e689fb634e9887"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_i16_range`](../../docs/core_catalog/bindings/document.lm2#L3848)

  Считывает 16-битное integer со знаком, гарантируя, что оно попадает в заданный диапазон.

  **Форма вызова [`mpack_expect_i16_range`](../../docs/core_catalog/bindings/document.lm2#L3848):**

  ```lm2
  document\binary\mpack\mpack_expect_i16_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 16 со знаком int.

  Возвращает min_value в случае возникновения ошибки.

  </details>

  **Реализация C:** [mpack-expect.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-292)

  Источник: [mpack-expect.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-350) · [LMX adapter: document.lm2:3839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3839) · [mpack-expect.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-358) · [LMX adapter: document.lm2:3839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3839)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_6047ed46ee3f45d2).

  <a id="reading-method-capi_6047ed46ee3f45d2"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_i32`](../../docs/core_catalog/bindings/document.lm2#L6233)

  Считывает 32-битное integer со знаком.

  **Форма вызова [`mpack_expect_i32`](../../docs/core_catalog/bindings/document.lm2#L6233):**

  ```lm2
  document\binary\mpack\mpack_expect_i32(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 32 со знаком int.

  Возвращает ноль в случае возникновения ошибки.

  </details>

  **Реализация C:** [mpack-expect.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-153)

  Источник: [mpack-expect.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-129) · [LMX adapter: document.lm2:6227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6227) · [mpack-expect.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-137) · [LMX adapter: document.lm2:6227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6227)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_bb4ab89d1895a207).

  <a id="reading-method-capi_bb4ab89d1895a207"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_i32_max`](../../docs/core_catalog/bindings/document.lm2#L3861)

  Считывает 32-битное integer со знаком, гарантируя, что оно равно как минимум нулю и максимум `max_value.`.

  **Форма вызова [`mpack_expect_i32_max`](../../docs/core_catalog/bindings/document.lm2#L3861):**

  ```lm2
  document\binary\mpack\mpack_expect_i32_max(input_reader input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 32 со знаком int.

  Возвращает 0 в случае возникновения ошибки.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-431) · [LMX adapter: document.lm2:3853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3853)

  Источник: [mpack-expect.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-422) · [LMX adapter: document.lm2:3853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3853) · [mpack-expect.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-431) · [LMX adapter: document.lm2:3853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3853)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_9d4a18b8308423c7).

  <a id="reading-method-capi_9d4a18b8308423c7"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_i32_range`](../../docs/core_catalog/bindings/document.lm2#L3875)

  Считывает 32-битное integer со знаком, гарантируя, что оно попадает в заданный диапазон.

  **Форма вызова [`mpack_expect_i32_range`](../../docs/core_catalog/bindings/document.lm2#L3875):**

  ```lm2
  document\binary\mpack\mpack_expect_i32_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 32 со знаком int.

  Возвращает min_value в случае возникновения ошибки.

  </details>

  **Реализация C:** [mpack-expect.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-293)

  Источник: [mpack-expect.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-360) · [LMX adapter: document.lm2:3866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3866) · [mpack-expect.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-368) · [LMX adapter: document.lm2:3866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3866)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_667c1e9bbb335a78).

  <a id="reading-method-capi_667c1e9bbb335a78"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_i64`](../../docs/core_catalog/bindings/document.lm2#L6243)

  Считывает 64-битное integer со знаком.

  **Форма вызова [`mpack_expect_i64`](../../docs/core_catalog/bindings/document.lm2#L6243):**

  ```lm2
  document\binary\mpack\mpack_expect_i64(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 64 со знаком int.

  Возвращает ноль в случае возникновения ошибки.

  </details>

  **Реализация C:** [mpack-expect.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-166)

  Источник: [mpack-expect.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-139) · [LMX adapter: document.lm2:6237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6237) · [mpack-expect.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-147) · [LMX adapter: document.lm2:6237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6237)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_20876c501cd88a1d).

  <a id="reading-method-capi_20876c501cd88a1d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_i64_max`](../../docs/core_catalog/bindings/document.lm2#L3888)

  Считывает 64-битное integer со знаком, гарантируя, что оно равно как минимум нулю и максимум `max_value.`.

  **Форма вызова [`mpack_expect_i64_max`](../../docs/core_catalog/bindings/document.lm2#L3888):**

  ```lm2
  document\binary\mpack\mpack_expect_i64_max(input_reader input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 64 со знаком int.

  Возвращает 0 в случае возникновения ошибки.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-444) · [LMX adapter: document.lm2:3880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3880)

  Источник: [mpack-expect.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-435) · [LMX adapter: document.lm2:3880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3880) · [mpack-expect.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-444) · [LMX adapter: document.lm2:3880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3880)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_1570642d089f3d89).

  <a id="reading-method-capi_1570642d089f3d89"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_i64_range`](../../docs/core_catalog/bindings/document.lm2#L3913)

  Считывает integer со знаком 64, гарантируя, что оно попадает в заданный диапазон.

  **Форма вызова [`mpack_expect_i64_range`](../../docs/core_catalog/bindings/document.lm2#L3913):**

  ```lm2
  document\binary\mpack\mpack_expect_i64_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 64 со знаком int.

  Возвращает min_value в случае возникновения ошибки.

  </details>

  **Реализация C:** [mpack-expect.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-294)

  Источник: [mpack-expect.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-370) · [LMX adapter: document.lm2:3904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3904) · [mpack-expect.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-378) · [LMX adapter: document.lm2:3904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3904)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_cb257899bf67ab6f).

  <a id="reading-method-capi_cb257899bf67ab6f"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_i8`](../../docs/core_catalog/bindings/document.lm2#L6259)

  Считывает 8-битное integer со знаком.

  **Форма вызова [`mpack_expect_i8`](../../docs/core_catalog/bindings/document.lm2#L6259):**

  ```lm2
  document\binary\mpack\mpack_expect_i8(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 8 со знаком int.

  Возвращает ноль в случае возникновения ошибки.

  </details>

  **Реализация C:** [mpack-expect.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-127)

  Источник: [mpack-expect.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-109) · [LMX adapter: document.lm2:6253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6253) · [mpack-expect.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-117) · [LMX adapter: document.lm2:6253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6253)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_506a0204980a8777).

  <a id="reading-method-capi_506a0204980a8777"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_i8_max`](../../docs/core_catalog/bindings/document.lm2#L3926)

  Считывает 8-битное integer со знаком, гарантируя, что оно равно как минимум нулю и максимум `max_value.`.

  **Форма вызова [`mpack_expect_i8_max`](../../docs/core_catalog/bindings/document.lm2#L3926):**

  ```lm2
  document\binary\mpack\mpack_expect_i8_max(input_reader input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 8 со знаком int.

  Возвращает 0 в случае возникновения ошибки.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-405) · [LMX adapter: document.lm2:3918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3918)

  Источник: [mpack-expect.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-396) · [LMX adapter: document.lm2:3918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3918) · [mpack-expect.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-405) · [LMX adapter: document.lm2:3918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3918)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_314b963af18503c1).

  <a id="reading-method-capi_314b963af18503c1"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\mpack_expect_i8_range`](../../docs/core_catalog/bindings/document.lm2#L3940)

  Считывает integer со знаком 8, гарантируя, что оно попадает в заданный диапазон.

  **Форма вызова [`mpack_expect_i8_range`](../../docs/core_catalog/bindings/document.lm2#L3940):**

  ```lm2
  document\binary\mpack\mpack_expect_i8_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 8 со знаком int.

  Возвращает min_value в случае возникновения ошибки.

  </details>

  **Реализация C:** [mpack-expect.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-291)

  Источник: [mpack-expect.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-340) · [LMX adapter: document.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3931) · [mpack-expect.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-348) · [LMX adapter: document.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3931)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_5a3e8af6a0752132).

  <a id="reading-method-capi_5a3e8af6a0752132"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_Finish`](../../docs/core_catalog/bindings/document.lm2#L13913)

  Убедитесь, что декодирование завершилось успешно.

  **Результат:** Внутренняя ошибка отслеживаемого декодирования или `QCBOR_SUCCESS`.

  См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

  Это всегда следует вызывать в конце декодирования, чтобы определить, успешно ли оно завершилось.  Для некоторых протоколов проверка return value может быть единственной необходимой проверкой ошибок.

  Это возвращает внутреннюю отслеживаемую ошибку, если декодер находится в состоянии ошибки, ту же самую, которую возвращает QCBORDecode_GetError().  Это выполняет окончательные проверки в конце декодирования и может также вернуть

  **Форма вызова [`QCBORDecode_Finish`](../../docs/core_catalog/bindings/document.lm2#L13913):**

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

  Источник: [qcbor_decode.c:2881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2881) · [qcbor_decode.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1189) · [LMX adapter: document.lm2:13893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13893)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c46dc32f0a97fc64).

  <a id="reading-method-capi_c46dc32f0a97fc64"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document\binary\QCBORDecode_PartialFinish`](../../docs/core_catalog/bindings/document.lm2#L10621)

  Возвращает количество byte, израсходованных на данный момент.

  **Результат:** То же, что QCBORDecode_Finish();

  Это в первую очередь предназначено для частичного декодирования последовательностей CBOR. Он аналогичен QCBORDecode_Finish(), за исключением того, что возвращает количество использованных byte и не вызывает деструктор для allocator string (см. `QCBORDecode_SetMemPool`()).

  Когда это вызывается до того, как все входные byte будут использованы, @ref QCBOR_ERR_EXTRA_BYTES будет возвращен, как это делает QCBORDecode_Finish(). При типичном использовании эта конкретная ошибка игнорируется.

  Декодирование с помощью того же `QCBORDecodeContext` может продолжаться после вызова this, и его можно вызывать много раз.

  Другой способ возобновить декодирование — вызвать QCBORDecode_Init() с недекодированными byte, но это работает только с последовательностями CBOR, когда декодирование остановлено без открытых array, карт или string byte.

  **Форма вызова [`QCBORDecode_PartialFinish`](../../docs/core_catalog/bindings/document.lm2#L10621):**

  ```lm2
  document\binary\qcbor\QCBORDecode_PartialFinish(input_pCtx input_puConsumed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:2853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2853)

  Источник: [qcbor_decode.c:2849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2849) · [qcbor_decode.h:1231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1231) · [LMX adapter: document.lm2:10605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10605)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d951d800ddd3c79e).

  <a id="reading-method-capi_d951d800ddd3c79e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
