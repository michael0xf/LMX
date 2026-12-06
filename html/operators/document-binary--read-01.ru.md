# Декодирование и чтение — 1

Декодирование и чтение — библиотеки Apache APR-util, CMP, MPack, QCBOR и TinyCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L604) | Чтение и запись MessagePack через функции ввода-вывода, переданные вызывающим кодом. |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L2466) | Чтение и запись MessagePack, теги и деревья. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L507) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L7817) | Кодирование и декодирование CBOR с поддержкой семантических тегов. |
| TinyCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L14425) | Компактный кодер и декодер CBOR с буферами вызывающего и явными результатами ошибок. |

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

- [`document\binary\QCBORDecode_EnterArray`](../../docs/core_catalog/bindings/document.lm2#L10100)

  Enter an array for decoding in bounded mode.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterArray(pCtx := input_pCtx; pItem := input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:650](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L650) · [qcbor_spiffy_decode.h:705](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L705)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a6c23271a94b39e4).

- [`document\binary\QCBORDecode_EnterArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L8459)

  Public function, see header qcbor/qcbor_decode.h file

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterArrayFromMapN(pMe := input_pMe; uLabel := input_uLabel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:4112](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4112) · [qcbor_spiffy_decode.h:708](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L708)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_84785822a1b275a1).

- [`document\binary\QCBORDecode_EnterArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9551)

  Public function, see header qcbor/qcbor_decode.h file

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterArrayFromMapSZ(pMe := input_pMe; szLabel := input_szLabel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:4127](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4127) · [qcbor_spiffy_decode.h:711](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L711)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_72788ab6dad08ce3).

- [`document\binary\QCBORDecode_EnterBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L9828)

  Decode some byte-string wrapped CBOR.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterBstrWrapped(pCtx := input_pCtx; uTagRequirement := input_uTagRequirement; pBstr := input_pBstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1950](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1950) · [qcbor_spiffy_decode.h:2002](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2002)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2928f73f1a1cb071).

- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapN`](../../docs/core_catalog/bindings/document.lm2#L8693)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterBstrWrappedFromMapN(pCtx := input_pCtx; nLabel := input_nLabel; uTagRequirement := input_uTagRequirement; pBstr := input_pBstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:2007](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2007)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_01f4e009dbd3f7e3).

- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9220)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterBstrWrappedFromMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uTagRequirement := input_uTagRequirement; pBstr := input_pBstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:2013](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2013)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b37ed48811b60e79).

- [`document\binary\QCBORDecode_EnterMap`](../../docs/core_catalog/bindings/document.lm2#L10126)

  Enter a map for decoding and searching.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterMap(pCtx := input_pCtx; pItem := input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:796](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L796) · [qcbor_spiffy_decode.h:851](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L851)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_68d6dd2a23e4c6ca).

- [`document\binary\QCBORDecode_EnterMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L8436)

  Public function, see header qcbor/qcbor_decode.h file

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterMapFromMapN(pCtx := input_pCtx; nLabel := input_nLabel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:4075](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4075) · [qcbor_spiffy_decode.h:854](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L854)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_aac9a0f6db3def5a).

- [`document\binary\QCBORDecode_EnterMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9528)

  Public function, see header qcbor/qcbor_decode.h file

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterMapFromMapSZ(pCtx := input_pCtx; szLabel := input_szLabel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:4092](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4092) · [qcbor_spiffy_decode.h:857](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L857)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6879d6e6fc80f44e).

- [`document\binary\QCBORDecode_ExitArray`](../../docs/core_catalog/bindings/document.lm2#L13170)

  Exit an array that has been enetered.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_ExitArray(pCtx := input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:714](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L714) · [qcbor_spiffy_decode.h:732](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L732)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0aca1ce275336039).

- [`document\binary\QCBORDecode_ExitBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L13178)

  Exit some bstr-wrapped CBOR has been enetered.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_ExitBstrWrapped(pCtx := input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:4495](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4495) · [qcbor_spiffy_decode.h:2019](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2019)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_e5e2233ceb82b1b7).

- [`document\binary\QCBORDecode_ExitMap`](../../docs/core_catalog/bindings/document.lm2#L13188)

  Exit a map that has been enetered.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_ExitMap(pCtx := input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:860](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L860) · [qcbor_spiffy_decode.h:878](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L878)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1d9b3ce434185c7f).

- [`document\binary\QCBORDecode_GetArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L8862)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetArrayFromMapN(pCtx := input_pCtx; nLabel := input_nLabel; pItem := input_pItem; pEncodedCBOR := input_pEncodedCBOR)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:784](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L784)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_dfccf4ca4e04e607).

- [`document\binary\QCBORDecode_GetArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9427)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetArrayFromMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; pItem := input_pItem; pEncodedCBOR := input_pEncodedCBOR)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:790](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L790)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_106eec530b745175).

- [`document\binary\QCBORDecode_GetB64InMapN`](../../docs/core_catalog/bindings/document.lm2#L8671)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64InMapN(pCtx := input_pCtx; nLabel := input_nLabel; uTagRequirement := input_uTagRequirement; pB64Text := input_pB64Text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1777](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1777)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ef0e3b8ac8d35bdb).

- [`document\binary\QCBORDecode_GetB64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9198)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64InMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uTagRequirement := input_uTagRequirement; pB64Text := input_pB64Text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1783](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1783)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b341e277a9e0c08c).

- [`document\binary\QCBORDecode_GetB64URLInMapN`](../../docs/core_catalog/bindings/document.lm2#L8679)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64URLInMapN(pCtx := input_pCtx; nLabel := input_nLabel; uTagRequirement := input_uTagRequirement; pB64Text := input_pB64Text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1814](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1814)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_63a3d6d4803e202d).

- [`document\binary\QCBORDecode_GetB64URLInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9206)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64URLInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uTagRequirement := input_uTagRequirement; pB64Text := input_pB64Text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1820](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1820)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b53fb4b2bbd70442).

- [`document\binary\QCBORDecode_GetBigFloatBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L8620)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatBigInMapN(pCtx := input_pCtx; nLabel := input_nLabel; uTagRequirement := input_uTagRequirement; MantissaBuffer := input_MantissaBuffer; pMantissa := input_pMantissa; pbMantissaIsNegative := input_pbMantissaIsNegative; pnExponent := input_pnExponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1694](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1694)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_911b17b72d9bfc62).

- [`document\binary\QCBORDecode_GetBigFloatBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9456)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatBigInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uTagRequirement := input_uTagRequirement; MantissaBuffer := input_MantissaBuffer; pMantissa := input_pMantissa; pbMantissaIsNegative := input_pbMantissaIsNegative; pnExponent := input_pnExponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1703](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1703)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a74b2b12c64faf8e).

- [`document\binary\QCBORDecode_GetBigFloatInMapN`](../../docs/core_catalog/bindings/document.lm2#L8838)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatInMapN(pCtx := input_pCtx; nLabel := input_nLabel; uTagRequirement := input_uTagRequirement; pnMantissa := input_pnMantissa; pnExponent := input_pnExponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1646](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1646)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2188b27a74c9fdc2).

- [`document\binary\QCBORDecode_GetBigFloatInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9396)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uTagRequirement := input_uTagRequirement; pnMantissa := input_pnMantissa; pnExponent := input_pnExponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1653](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1653)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2a9603369b985c79).

- [`document\binary\QCBORDecode_GetBignumInMapN`](../../docs/core_catalog/bindings/document.lm2#L8790)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBignumInMapN(pCtx := input_pCtx; nLabel := input_nLabel; uTagRequirement := input_uTagRequirement; pValue := input_pValue; pbIsNegative := input_pbIsNegative)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1457](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1457)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_08e421a21f242338).

- [`document\binary\QCBORDecode_GetBignumInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9142)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBignumInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uTagRequirement := input_uTagRequirement; pValue := input_pValue; pbIsNegative := input_pbIsNegative)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1464](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1464)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d7edbfc5536ee5b3).

- [`document\binary\QCBORDecode_GetBinaryUUIDInMapN`](../../docs/core_catalog/bindings/document.lm2#L8757)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBinaryUUIDInMapN(pCtx := input_pCtx; nLabel := input_nLabel; uTagRequirement := input_uTagRequirement; pUUID := input_pUUID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1937](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1937)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c36eb74f122f813a).

- [`document\binary\QCBORDecode_GetBinaryUUIDInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9284)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBinaryUUIDInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uTagRequirement := input_uTagRequirement; pUUID := input_pUUID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1943](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1943)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_5cdc575c2bfcd25f).

- [`document\binary\QCBORDecode_GetBoolInMapN`](../../docs/core_catalog/bindings/document.lm2#L8908)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBoolInMapN(pCtx := input_pCtx; nLabel := input_nLabel; pbBool := input_pbBool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1144](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1144)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_834b21dd3cd1a045).

- [`document\binary\QCBORDecode_GetBoolInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9298)

  Public function, see header qcbor/qcbor_decode.h file

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBoolInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; pbBool := input_pbBool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:4589](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4589) · [qcbor_spiffy_decode.h:1149](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1149)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a7f35d7f0e950820).

- [`document\binary\QCBORDecode_GetByteStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L8883)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetByteStringInMapN(pCtx := input_pCtx; nLabel := input_nLabel; pBytes := input_pBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:478](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L478)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3c090c61e6666667).

- [`document\binary\QCBORDecode_GetByteStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9171)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetByteStringInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; pBytes := input_pBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:483](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L483)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_e2b4c2e5e0bbe7f0).

- [`document\binary\QCBORDecode_GetDateStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L8707)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDateStringInMapN(pCtx := input_pCtx; nLabel := input_nLabel; uTagRequirement := input_uTagRequirement; pDateString := input_pDateString)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1254](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1254)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7bb249e46163df25).

- [`document\binary\QCBORDecode_GetDateStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9234)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDateStringInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uTagRequirement := input_uTagRequirement; pDateString := input_pDateString)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1260](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1260)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c867b9752a83652e).

- [`document\binary\QCBORDecode_GetDaysStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L8715)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDaysStringInMapN(pCtx := input_pCtx; nLabel := input_nLabel; uTagRequirement := input_uTagRequirement; pDateString := input_pDateString)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1290](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1290)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a465f4c36b50bb92).

- [`document\binary\QCBORDecode_GetDaysStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9242)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDaysStringInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uTagRequirement := input_uTagRequirement; pDateString := input_pDateString)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1296](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1296)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6b38df4a184f64e1).

- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L8640)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionBigInMapN(pCtx := input_pCtx; nLabel := input_nLabel; uTagRequirement := input_uTagRequirement; MantissaBuffer := input_MantissaBuffer; pbMantissaIsNegative := input_pbMantissaIsNegative; pbIsNegative := input_pbIsNegative; pnExponent := input_pnExponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1594](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1594)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ba9538e5e36ec1a0).

- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9467)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionBigInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uTagRequirement := input_uTagRequirement; MantissaBuffer := input_MantissaBuffer; pMantissa := input_pMantissa; pbMantissaIsNegative := input_pbMantissaIsNegative; pnExponent := input_pnExponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1603](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1603)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_99f1713232cc2a93).

- [`document\binary\QCBORDecode_GetDecimalFractionInMapN`](../../docs/core_catalog/bindings/document.lm2#L8847)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionInMapN(pCtx := input_pCtx; nLabel := input_nLabel; uTagRequirement := input_uTagRequirement; pnMantissa := input_pnMantissa; pnExponent := input_pnExponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1527](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1527)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b5bb981e04cc1f85).

- [`document\binary\QCBORDecode_GetDecimalFractionInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9412)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionInMapSZ(pMe := input_pMe; szLabel := input_szLabel; uTagRequirement := input_uTagRequirement; pnMantissa := input_pnMantissa; pnExponent := input_pnExponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1534](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1534)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_48aee0961251bbd0).

- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L8573)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvertAllInMapN(pCtx := input_pCtx; nLabel := input_nLabel; uConvertTypes := input_uConvertTypes; pdValue := input_pdValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:635](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L635)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_4a600a216af48471).

- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9101)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvertAllInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uConvertTypes := input_uConvertTypes; pdValue := input_pdValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:641](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L641)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_811c49839eea803e).

- [`document\binary\QCBORDecode_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L8581)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvertInMapN(pCtx := input_pCtx; nLabel := input_nLabel; uConvertTypes := input_uConvertTypes; pdValue := input_pdValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:594](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L594)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0552689181f9a7f1).

- [`document\binary\QCBORDecode_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9109)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvertInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uConvertTypes := input_uConvertTypes; pdValue := input_pdValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:600](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L600)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_db27994ce0e48d67).

- [`document\binary\QCBORDecode_GetDoubleInMapN`](../../docs/core_catalog/bindings/document.lm2#L8961)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleInMapN(pCtx := input_pCtx; nLabel := input_nLabel; pdValue := input_pdValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:547](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L547)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c2df94aaed52fd87).

- [`document\binary\QCBORDecode_GetDoubleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9480)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; pdValue := input_pdValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:552](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L552)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3b67c2aa9cc2be09).

- [`document\binary\QCBORDecode_GetEpochDateInMapN`](../../docs/core_catalog/bindings/document.lm2#L8821)

  Public function, see header qcbor/qcbor_spiffy_decode.h file

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDateInMapN(pCtx := input_pCtx; nLabel := input_nLabel; uTagRequirement := input_uTagRequirement; pnTime := input_pnTime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:4757](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4757) · [qcbor_spiffy_decode.h:1351](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1351)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_02a1ddd2f526091c).

- [`document\binary\QCBORDecode_GetEpochDateInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9361)

  Public function, see header qcbor/qcbor_spiffy_decode.h file

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDateInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uTagRequirement := input_uTagRequirement; pnTime := input_pnTime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:4772](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4772) · [qcbor_spiffy_decode.h:1357](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1357)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0fa4bd328b692ff6).

- [`document\binary\QCBORDecode_GetEpochDaysInMapN`](../../docs/core_catalog/bindings/document.lm2#L8806)

  Public function, see header qcbor/qcbor_decode.h

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDaysInMapN(pCtx := input_pCtx; nLabel := input_nLabel; uTagRequirement := input_uTagRequirement; pnDays := input_pnDays)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:4853](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4853) · [qcbor_spiffy_decode.h:1388](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1388)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_db441bd5632fbb0b).

- [`document\binary\QCBORDecode_GetEpochDaysInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9346)

  Public function, see header qcbor/qcbor_decode.h

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDaysInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uTagRequirement := input_uTagRequirement; pnDays := input_pnDays)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:4868](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4868) · [qcbor_spiffy_decode.h:1394](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1394)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f5f5771a986bcb2d).

- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L8490)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64ConvertAllInMapN(pCtx := input_pCtx; nLabel := input_nLabel; uConvertTypes := input_uConvertTypes; pnValue := input_pnValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:343](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1adb48ac336f51ca).

- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9030)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64ConvertAllInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uConvertTypes := input_uConvertTypes; pnValue := input_pnValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:349](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L349)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ec5424325926d34e).

- [`document\binary\QCBORDecode_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L8498)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64ConvertInMapN(pCtx := input_pCtx; nLabel := input_nLabel; uConvertTypes := input_uConvertTypes; pnValue := input_pnValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:288](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L288)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3d48bfc090753083).

- [`document\binary\QCBORDecode_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9038)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64ConvertInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uConvertTypes := input_uConvertTypes; pnValue := input_pnValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:294](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_fadd33cdeb17846d).

- [`document\binary\QCBORDecode_GetInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L8921)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64InMapN(pCtx := input_pCtx; nLabel := input_nLabel; pnValue := input_pnValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:235](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ee64f8dd8efc3884).

- [`document\binary\QCBORDecode_GetInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9086)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64InMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; pnValue := input_pnValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:240](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_cd03128b56f6de1f).

- [`document\binary\QCBORDecode_GetItemInMapN`](../../docs/core_catalog/bindings/document.lm2#L8656)

  Get an item in map by label and type.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetItemInMapN(pCtx := input_pCtx; nLabel := input_nLabel; uQcborType := input_uQcborType; pItem := input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:3531](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3531) · [qcbor_spiffy_decode.h:966](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L966)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_01056ac818259299).

- [`document\binary\QCBORDecode_GetItemInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9158)

  Public function, see header qcbor/qcbor_decode.h file

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetItemInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uQcborType := input_uQcborType; pItem := input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:3570](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3570) · [qcbor_spiffy_decode.h:1007](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1007)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b66ba4262de31122).

- [`document\binary\QCBORDecode_GetItemsInMap`](../../docs/core_catalog/bindings/document.lm2#L10085)

  Get multiple labeled items from a CBOR map efficiently.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetItemsInMap(pCtx := input_pCtx; pItemList := input_pItemList)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:3982](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3982) · [qcbor_spiffy_decode.h:1013](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1013)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a9f0d8abb54d91b2).

- [`document\binary\QCBORDecode_GetItemsInMapWithCallback`](../../docs/core_catalog/bindings/document.lm2#L10142)

  Get a group of labeled items all at once from a map with a callback.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetItemsInMapWithCallback(pCtx := input_pCtx; pItemList := input_pItemList; pCallbackCtx := input_pCallbackCtx; pfCB := input_pfCB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:3992](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3992) · [qcbor_spiffy_decode.h:1094](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1094)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3b10f3f342b58df9).

- [`document\binary\QCBORDecode_GetMIMEMessageInMapN`](../../docs/core_catalog/bindings/document.lm2#L8774)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMIMEMessageInMapN(pCtx := input_pCtx; nLabel := input_nLabel; uTagRequirement := input_uTagRequirement; pMessage := input_pMessage; pbIsTag257 := input_pbIsTag257)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1899](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1899)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ea5e1eb3196af387).

- [`document\binary\QCBORDecode_GetMIMEMessageInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9126)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMIMEMessageInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uTagRequirement := input_uTagRequirement; pMessage := input_pMessage; pbIsTag257 := input_pbIsTag257)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1907](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1907)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_89e0775921dbb7e4).

- [`document\binary\QCBORDecode_GetMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L8870)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMapFromMapN(pCtx := input_pCtx; nLabel := input_nLabel; pItem := input_pItem; pEncodedCBOR := input_pEncodedCBOR)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:930](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L930)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_fd9c983236d57170).

- [`document\binary\QCBORDecode_GetMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9435)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMapFromMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; pItem := input_pItem; pEncodedCBOR := input_pEncodedCBOR)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:936](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L936)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d5e71383d045ac66).

- [`document\binary\QCBORDecode_GetNullInMapN`](../../docs/core_catalog/bindings/document.lm2#L8442)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNullInMapN(pCtx := input_pCtx; nLabel := input_nLabel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1168](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1168)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_695e6a75d6ff24cd).

- [`document\binary\QCBORDecode_GetNullInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9534)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNullInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1172](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1172)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f5bd69e163543174).

- [`document\binary\QCBORDecode_GetRegexInMapN`](../../docs/core_catalog/bindings/document.lm2#L8729)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetRegexInMapN(pCtx := input_pCtx; nLabel := input_nLabel; uTagRequirement := input_uTagRequirement; pRegex := input_pRegex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1849](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1849)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c7bc51f1783517d2).

- [`document\binary\QCBORDecode_GetRegexInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9256)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetRegexInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uTagRequirement := input_uTagRequirement; pRegex := input_pRegex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1855](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1855)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a140aa3aab0ab591).

- [`document\binary\QCBORDecode_GetSimpleInMapN`](../../docs/core_catalog/bindings/document.lm2#L8948)

  Public function, see header qcbor/qcbor_decode.h file

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetSimpleInMapN(pCtx := input_pCtx; nLabel := input_nLabel; puSimpleValue := input_puSimpleValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:4664](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4664) · [qcbor_spiffy_decode.h:1218](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1218)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_04e2d4372bf0581d).

- [`document\binary\QCBORDecode_GetSimpleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9330)

  Public function, see header qcbor/qcbor_decode.h file

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetSimpleInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; puSimpleValue := input_puSimpleValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:4677](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4677) · [qcbor_spiffy_decode.h:1223](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1223)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7b6bcef90ca90c5c).

- [`document\binary\QCBORDecode_GetTextStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L8895)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetTextStringInMapN(pCtx := input_pCtx; nLabel := input_nLabel; pText := input_pText)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:508](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L508)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b6d5d2cfd99dec7a).

- [`document\binary\QCBORDecode_GetTextStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9183)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetTextStringInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; pText := input_pText)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:513](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L513)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2560018ff2cb1db7).

- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L8532)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertAllInMapN(pCtx := input_pCtx; nLabel := input_nLabel; uConvertTypes := input_uConvertTypes; puValue := input_puValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:446](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L446)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_310a2dfb181804d0).

- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9495)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertAllInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uConvertTypes := input_uConvertTypes; puValue := input_puValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:452](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L452)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9ad6ff6216da4f4d).

- [`document\binary\QCBORDecode_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L8540)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertInMapN(pCtx := input_pCtx; nLabel := input_nLabel; uConvertTypes := input_uConvertTypes; puValue := input_puValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:415](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L415)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_8ca8f441ec027697).

- [`document\binary\QCBORDecode_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9503)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uConvertTypes := input_uConvertTypes; puValue := input_puValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:421](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L421)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_da46b3f11f7aa5ed).

- [`document\binary\QCBORDecode_GetUInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L8934)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64InMapN(pCtx := input_pCtx; nLabel := input_nLabel; puValue := input_puValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:375](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L375)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2fb9c759a0a3e8e9).

- [`document\binary\QCBORDecode_GetUInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9516)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64InMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; puValue := input_puValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:380](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_563fe7284d056dfe).

- [`document\binary\QCBORDecode_GetURIInMapN`](../../docs/core_catalog/bindings/document.lm2#L8743)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetURIInMapN(pCtx := input_pCtx; nLabel := input_nLabel; uTagRequirement := input_uTagRequirement; pURI := input_pURI)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1739](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1739)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6ccdaf0d4de17daa).

- [`document\binary\QCBORDecode_GetURIInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9270)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetURIInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uTagRequirement := input_uTagRequirement; pURI := input_pURI)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1745](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1745)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_fb62d6ebba42dfff).

- [`document\binary\QCBORDecode_GetUndefinedInMapN`](../../docs/core_catalog/bindings/document.lm2#L8448)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUndefinedInMapN(pCtx := input_pCtx; nLabel := input_nLabel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1191](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1191)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_90bbd4741ef9d6a1).

- [`document\binary\QCBORDecode_GetUndefinedInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9540)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUndefinedInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1195](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_26f242b70a10b3c6).

- [`document\binary\QCBORDecode_Private_EnterBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L9751)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_EnterBoundedMapOrArray(pCtx := input_pCtx; uType := input_uType; pItem := input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:2068](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2068) · [qcbor_spiffy_decode.h:2070](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2070)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_5b008b01cfe3c1ed).

- [`document\binary\QCBORDecode_Private_ExitBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L9689)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_ExitBoundedMapOrArray(pCtx := input_pCtx; uType := input_uType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:2074](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2074) · [qcbor_spiffy_decode.h:2076](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2076)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7a15f3ff18fbde70).

- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L8599)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetDoubleConvertInMapN(pCtx := input_pCtx; nLabel := input_nLabel; uConvertTypes := input_uConvertTypes; pdValue := input_pdValue; pItem := input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:2112](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2112) · [qcbor_spiffy_decode.h:2114](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2114)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f7b3fd051f9181b8).

- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9316)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetDoubleConvertInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uConvertTypes := input_uConvertTypes; pdValue := input_pdValue; pItem := input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:2120](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2120) · [qcbor_spiffy_decode.h:2122](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2122)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_eebb4071c7a5f6cc).

- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L8517)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetInt64ConvertInMapN(pCtx := input_pCtx; nLabel := input_nLabel; uConvertTypes := input_uConvertTypes; pnValue := input_pnValue; pItem := input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:5605](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L5605) · [qcbor_spiffy_decode.h:2087](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2087)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1d18962b5ec167d0).

- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9073)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetInt64ConvertInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uConvertTypes := input_uConvertTypes; pnValue := input_pnValue; pItem := input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:5633](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L5633) · [qcbor_spiffy_decode.h:2095](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2095)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f6d5c30954f1a357).

- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L8475)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetTaggedStringInMapN(pCtx := input_pCtx; nLabel := input_nLabel; TagSpec := input_TagSpec; pString := input_pString)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:2158](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2158) · [qcbor_spiffy_decode.h:2160](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2160)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c80661fbe60b893c).

- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9054)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetTaggedStringInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; TagSpec := input_TagSpec; pString := input_pString)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:2165](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2165) · [qcbor_spiffy_decode.h:2167](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2167)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2428de3807fdc886).

- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L8558)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetUInt64ConvertInMapN(pCtx := input_pCtx; nLabel := input_nLabel; uConvertTypes := input_uConvertTypes; puValue := input_puValue; pItem := input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:2051](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2051) · [qcbor_spiffy_decode.h:2053](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2053)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b2b95ee9d6aa6758).

- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9379)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetUInt64ConvertInMapSZ(pCtx := input_pCtx; szLabel := input_szLabel; uConvertTypes := input_uConvertTypes; puValue := input_puValue; pItem := input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:2060](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2060) · [qcbor_spiffy_decode.h:2062](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2062)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3a96df8b7b7e60e0).

- [`document\binary\cmp_read_array`](../../docs/core_catalog/bindings/document.lm2#L2011)

  Reads an array from the backend

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_array(ctx := input_ctx; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:311](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L311) · [cmp.h:312](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L312)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_22f8817c61e3d3ba).

- [`document\binary\cmp_read_map`](../../docs/core_catalog/bindings/document.lm2#L2025)

  Reads a map from the backend

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_map(ctx := input_ctx; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:314](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L314) · [cmp.h:315](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L315)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2240241f04c0eaf3).

- [`document\binary\mpack_expect_array`](../../docs/core_catalog/bindings/document.lm2#L6083)

  Reads the start of an array, returning its element count.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_array(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:758](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L758) · [mpack-expect.h:773](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L773)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9f6760b4349cb649).

- [`document\binary\mpack_expect_array_alloc_impl`](../../docs/core_catalog/bindings/document.lm2#L4882)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_array_alloc_impl(reader := input_reader; element_size := input_element_size; max_count := input_max_count; out_count := input_out_count; allow_nil := input_allow_nil)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:912](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L912) · [mpack-expect.h:914](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L914)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7ef73a778685a783).

- [`document\binary\mpack_expect_array_match`](../../docs/core_catalog/bindings/document.lm2#L4170)

  Reads the start of an array of the exact size given.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_array_match(reader := input_reader; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:805](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L805) · [mpack-expect.h:814](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L814)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d2dfe3f11d0f4cc4).

- [`document\binary\mpack_expect_array_max`](../../docs/core_catalog/bindings/document.lm2#L4204)

  Reads the start of an array with a number of elements at most `max_count`, returning its element count.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_array_max(reader := input_reader; max_count := input_max_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:789](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L789) · [mpack-expect.h:801](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L801)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6da1293e72cb83a7).

- [`document\binary\mpack_expect_array_max_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4297)

  Reads a nil node or the start of an array with a number of elements at most max_count, returning whether an array was read and placing its number of key/value pairs in count.

  **Результат:** `true` if an array was read successfully; `false` if nil was read
  or an error occurred.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_array_max_or_nil(reader := input_reader; max_count := input_max_count; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:839](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L839) · [mpack-expect.h:852](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L852)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fb47e23f4183e06d).

- [`document\binary\mpack_expect_array_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4555)

  Reads a nil node or the start of an array, returning whether an array was read and placing its number of elements in count.

  **Результат:** `true` if an array was read successfully; `false` if nil was read
  or an error occurred.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_array_or_nil(reader := input_reader; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:816](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L816) · [mpack-expect.h:837](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L837)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_1e82a50ef8dea3e4).

- [`document\binary\mpack_expect_array_range`](../../docs/core_catalog/bindings/document.lm2#L4258)

  Reads the start of an array with a number of elements in the given range, returning its element count.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_array_range(reader := input_reader; min_count := input_min_count; max_count := input_max_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:775](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L775) · [mpack-expect.h:787](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L787)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5c3868ed453f38fb).

### Числа и логические значения

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `ctx`, `reader`, `pUInBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `result`, `value`, `pnValue`, `puValue`, `pItem`, `pValue`, `pdValue`, `pbBool` | Места для прочитанного элемента или типизированного результата. QCBOR заполняет их при успешном чтении; состояние ошибки хранится в его контексте. |
| `pMantissa`, `MantissaBuffer` | Диапазон байтов/текста, вложенный CBOR или место для мантиссы. Представления диапазонов содержат адрес и длину; отдельный MantissaBuffer предоставляет память для результата. |
| `uConvertTypes`, `uTagRequirement`, `min_value`, `max_value` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `dest` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |

- [`document\binary\QCBORDecode_GetBigFloat`](../../docs/core_catalog/bindings/document.lm2#L10003)

  Decode the next item as a big float.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloat(pCtx := input_pCtx; uTagRequirement := input_uTagRequirement; pnMantissa := input_pnMantissa; pnExponent := input_pnExponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1612](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1612) · [qcbor_spiffy_decode.h:1640](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1640)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c235b44fb7f0aa02).

- [`document\binary\QCBORDecode_GetBigFloatBig`](../../docs/core_catalog/bindings/document.lm2#L9713)

  Decode the next item as a big float with a big number mantissa.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatBig(pCtx := input_pCtx; uTagRequirement := input_uTagRequirement; MantissaBuffer := input_MantissaBuffer; pMantissa := input_pMantissa; pbMantissaIsNegative := input_pbMantissaIsNegative; pnExponent := input_pnExponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1660](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1660) · [qcbor_spiffy_decode.h:1686](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1686)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_649f8d0f0917d253).

- [`document\binary\QCBORDecode_GetBignum`](../../docs/core_catalog/bindings/document.lm2#L9939)

  Decode the next item as a big number.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBignum(pCtx := input_pCtx; uTagRequirement := input_uTagRequirement; pValue := input_pValue; pbIsNegative := input_pbIsNegative)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1402](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1402) · [qcbor_spiffy_decode.h:1451](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1451)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3aed8a430d485ca3).

- [`document\binary\QCBORDecode_GetBool`](../../docs/core_catalog/bindings/document.lm2#L10250)

  Decode the next item as a Boolean.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBool(pCtx := input_pCtx; pbBool := input_pbBool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:4563](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4563) · [qcbor_spiffy_decode.h:1127](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1127)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_27686f8d5cf74f40).

- [`document\binary\QCBORDecode_GetDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L10019)

  Decode the next item as a decimal fraction.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFraction(pCtx := input_pCtx; uTagRequirement := input_uTagRequirement; pnMantissa := input_pnMantissa; pnExponent := input_pnExponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1474](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1474) · [qcbor_spiffy_decode.h:1521](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1521)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1cd7f8e99f6b4afb).

- [`document\binary\QCBORDecode_GetDecimalFractionBig`](../../docs/core_catalog/bindings/document.lm2#L9737)

  Decode the next item as a decimal fraction with a big number mantissa.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionBig(pCtx := input_pCtx; uTagRequirement := input_uTagRequirement; MantissaBuffer := input_MantissaBuffer; pMantissa := input_pMantissa; pbMantissaIsNegative := input_pbMantissaIsNegative; pnExponent := input_pnExponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1541](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1541) · [qcbor_spiffy_decode.h:1586](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1586)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_674286e72af02209).

- [`document\binary\QCBORDecode_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L10305)

  Decode next item into a double floating-point value.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDouble(pCtx := input_pCtx; pValue := input_pValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:521](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L521) · [qcbor_spiffy_decode.h:543](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L543)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_e27c798bae766011).

- [`document\binary\QCBORDecode_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L9651)

  Decode next item into a double floating-point with basic conversion.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvert(pCtx := input_pCtx; uConvertTypes := input_uConvertTypes; pdValue := input_pdValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:557](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L557) · [qcbor_spiffy_decode.h:589](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L589)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2722a07809cd7d6a).

- [`document\binary\QCBORDecode_GetDoubleConvertAll`](../../docs/core_catalog/bindings/document.lm2#L9661)

  Decode next item as a double floating-point value with conversion.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvertAll(pCtx := input_pCtx; uConvertTypes := input_uConvertTypes; pdValue := input_pdValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:606](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L606) · [qcbor_spiffy_decode.h:630](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L630)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_fbc597a058dd8249).

- [`document\binary\QCBORDecode_GetInt64`](../../docs/core_catalog/bindings/document.lm2#L10264)

  Decode next item into a signed 64-bit integer.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64(pCtx := input_pCtx; pnValue := input_pnValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:209](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L209) · [qcbor_spiffy_decode.h:231](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9d8eceb67b66215c).

- [`document\binary\QCBORDecode_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L9565)

  Decode next item into a signed 64-bit integer with basic conversions.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64Convert(pCtx := input_pCtx; uConvertTypes := input_uConvertTypes; pnValue := input_pnValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:245](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L245) · [qcbor_spiffy_decode.h:283](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_970e70b4591166b4).

- [`document\binary\QCBORDecode_GetInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L9576)

  Decode next item into a signed 64-bit integer with conversions.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64ConvertAll(pCtx := input_pCtx; uConvertTypes := input_uConvertTypes; pnValue := input_pnValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:300](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L300) · [qcbor_spiffy_decode.h:338](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ff1b8edb11b428be).

- [`document\binary\QCBORDecode_GetUInt64`](../../docs/core_catalog/bindings/document.lm2#L10277)

  Decode next item into an unsigned 64-bit integer.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64(pCtx := input_pCtx; puValue := input_puValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:355](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L355) · [qcbor_spiffy_decode.h:371](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L371)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_51538dae0c49d0db).

- [`document\binary\QCBORDecode_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L9609)

  Decode next item as an unsigned 64-bit integer with basic conversions.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64Convert(pCtx := input_pCtx; uConvertTypes := input_uConvertTypes; puValue := input_puValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:385](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L385) · [qcbor_spiffy_decode.h:410](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L410)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_801c46144f508163).

- [`document\binary\QCBORDecode_GetUInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L9620)

  Decode next item into an unsigned 64-bit integer with conversions

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertAll(pCtx := input_pCtx; uConvertTypes := input_uConvertTypes; puValue := input_puValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:427](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L427) · [qcbor_spiffy_decode.h:441](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L441)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ec2820adcacffe4e).

- [`document\binary\QCBORDecode_Private_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L9677)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetDoubleConvert(pCtx := input_pCtx; uConvertTypes := input_uConvertTypes; pValue := input_pValue; pItem := input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:2105](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2105) · [qcbor_spiffy_decode.h:2107](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2107)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_5664cafa407a243a).

- [`document\binary\QCBORDecode_Private_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L9592)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetInt64Convert(pCtx := input_pCtx; uConvertTypes := input_uConvertTypes; pnValue := input_pnValue; pItem := input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:5579](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L5579) · [qcbor_spiffy_decode.h:2080](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2080)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0522e8e7ca85bde7).

- [`document\binary\QCBORDecode_Private_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L9636)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetUInt64Convert(pCtx := input_pCtx; uConvertTypes := input_uConvertTypes; puValue := input_puValue; pItem := input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:2043](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2043) · [qcbor_spiffy_decode.h:2045](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2045)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ae754ec887b38f9d).

- [`document\binary\QCBOR_Int64ToInt16`](../../docs/core_catalog/bindings/document.lm2#L8188)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToInt16(src := input_src; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.h:1431](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1431)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_184149f1790c3fd9).

- [`document\binary\QCBOR_Int64ToInt32`](../../docs/core_catalog/bindings/document.lm2#L8203)

  Convert int64_t to smaller integers safely.

  **Результат:** 0 on success -1 if not

  When decoding an integer, the CBOR decoder will return the value as
  an int64_t unless the integer is in the range of `INT64_MAX` and

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToInt32(src := input_src; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.h:1376](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1376) · [qcbor_decode.h:1420](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1420)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_546e7d5689646c22).

- [`document\binary\QCBOR_Int64ToInt8`](../../docs/core_catalog/bindings/document.lm2#L8215)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToInt8(src := input_src; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.h:1442](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1442)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_845ac6e0e0f25127).

- [`document\binary\QCBOR_Int64ToUInt16`](../../docs/core_catalog/bindings/document.lm2#L8228)

  https://github.com/laurencelundblade/QCBOR/pull/243 For backwards compatibility

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToUInt16(src := input_src; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.h:1463](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1463) · [qcbor_decode.h:1470](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1470)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_234fe67188b9f63a).

- [`document\binary\QCBOR_Int64ToUInt32`](../../docs/core_catalog/bindings/document.lm2#L8240)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToUInt32(src := input_src; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.h:1453](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1453)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_52eb45f95e93d967).

- [`document\binary\QCBOR_Int64ToUInt64`](../../docs/core_catalog/bindings/document.lm2#L8252)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToUInt64(src := input_src; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.h:1492](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1492)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ba828d1b854b3473).

- [`document\binary\QCBOR_Int64ToUInt8`](../../docs/core_catalog/bindings/document.lm2#L8264)

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToUInt8(src := input_src; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.h:1481](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1481)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1fc93f5293e1d3a1).

- [`document\binary\UsefulInputBuf_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L13464)

  Get a double out of the input buffer.

  **Результат:** The double.

  See UsefulInputBuf_GetByte(). This works the same, except it
  returns a double and eight bytes are consumed.

  The input bytes are interpreted in network order (big endian).

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetDouble(pUInBuf := input_pUInBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:1681](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1681) · [UsefulBuf.h:1693](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1693)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_504386a0c9c591cd).

- [`document\binary\UsefulInputBuf_GetFloat`](../../docs/core_catalog/bindings/document.lm2#L13476)

  Get a float out of the input buffer.

  **Результат:** The float.

  See UsefulInputBuf_GetByte(). This works the same, except it
  returns a float and four bytes are consumed.

  The input bytes are interpreted in network order (big endian).

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetFloat(pUInBuf := input_pUInBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:1666](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1666) · [UsefulBuf.h:1678](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1678)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1317c3095427c1ab).

- [`document\binary\UsefulInputBuf_GetUint16`](../../docs/core_catalog/bindings/document.lm2#L13412)

  Get a `uint16_t` out of the input buffer.

  **Результат:** The `uint16_t.`

  See UsefulInputBuf_GetByte(). This works the same, except it returns
  a `uint16_t` and two bytes are consumed.

  The input bytes are interpreted in network order (big endian).

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetUint16(pUInBuf := input_pUInBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:1620](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1620) · [UsefulBuf.h:1632](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1632)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_eb0e3dc508d72e21).

- [`document\binary\UsefulInputBuf_GetUint32`](../../docs/core_catalog/bindings/document.lm2#L13424)

  Get a `uint32_t` out of the input buffer.

  **Результат:** The `uint32_t.`

  See UsefulInputBuf_GetByte(). This works the same, except it
  returns a `uint32_t` and four bytes are consumed.

  The input bytes are interpreted in network order (big endian).

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetUint32(pUInBuf := input_pUInBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:1635](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1635) · [UsefulBuf.h:1647](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1647)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d9ba3a0ce6356a5c).

- [`document\binary\UsefulInputBuf_GetUint64`](../../docs/core_catalog/bindings/document.lm2#L13436)

  Get a `uint64_t` out of the input buffer.

  **Результат:** The uint64_t.

  See UsefulInputBuf_GetByte(). This works the same, except it returns
  a `uint64_t` and eight bytes are consumed.

  The input bytes are interpreted in network order (big endian).

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetUint64(pUInBuf := input_pUInBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:1650](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1650) · [UsefulBuf.h:1662](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1662)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2df488b78cacc601).

- [`document\binary\cbor_value_get_boolean`](../../docs/core_catalog/bindings/document.lm2#L14799)

  **Форма вызова:**

  ```lm2
  document\binary\tinycbor\cbor_value_get_boolean(value := input_value; result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cbor.h:393](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L393)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_a607f29694608a30).

- [`document\binary\cbor_value_get_double`](../../docs/core_catalog/bindings/document.lm2#L14862)

  **Форма вызова:**

  ```lm2
  document\binary\tinycbor\cbor_value_get_double(value := input_value; result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cbor.h:626](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L626)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_f4720e281781dbf1).

- [`document\binary\cbor_value_get_float`](../../docs/core_catalog/bindings/document.lm2#L14890)

  **Форма вызова:**

  ```lm2
  document\binary\tinycbor\cbor_value_get_float(value := input_value; result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cbor.h:614](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_b567ed393663c1b9).

- [`document\binary\cbor_value_get_half_float`](../../docs/core_catalog/bindings/document.lm2#L14712)

  **Форма вызова:**

  ```lm2
  document\binary\tinycbor\cbor_value_get_half_float(value := input_value; result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cbor.h:602](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L602)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_92141182197db987).

- [`document\binary\cbor_value_get_half_float_as_float`](../../docs/core_catalog/bindings/document.lm2#L14900)

  Retrieves the CBOR half-precision floating point (16-bit) value that \a value points to, converts it to the float and store it in `result.` If the iterator `value` does not point to a half-precision floating point value, the behavior is undefined, so checking with \ref cbor_value_get_type or with `cbor_value_is_half_float` is recommended.

  **Форма вызова:**

  ```lm2
  document\binary\tinycbor\cbor_value_get_half_float_as_float(value := input_value; result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cborparser_float.c:32](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser_float.c#L32) · [cbor.h:601](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L601)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_05129816d65d6dbc).

- [`document\binary\cbor_value_get_int`](../../docs/core_catalog/bindings/document.lm2#L14912)

  **Форма вызова:**

  ```lm2
  document\binary\tinycbor\cbor_value_get_int(value := input_value; result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cbor.h:441](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L441)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_0b05eaa3e1907afb).

- [`document\binary\cbor_value_get_int64`](../../docs/core_catalog/bindings/document.lm2#L14811)

  **Форма вызова:**

  ```lm2
  document\binary\tinycbor\cbor_value_get_int64(value := input_value; result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cbor.h:432](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L432)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_2094ede705034a7d).

- [`document\binary\cbor_value_get_int64_checked`](../../docs/core_catalog/bindings/document.lm2#L14820)

  Retrieves the CBOR integer value that `value` points to and stores it in \a result. If the iterator `value` does not point to an integer value, the behavior is undefined, so checking with `cbor_value_get_type` or with cbor_value_is_integer is recommended.

  **Форма вызова:**

  ```lm2
  document\binary\tinycbor\cbor_value_get_int64_checked(value := input_value; result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cborparser.c:788](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L788) · [cbor.h:450](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L450)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_0a8987391e21c175).

- [`document\binary\cbor_value_get_int_checked`](../../docs/core_catalog/bindings/document.lm2#L14921)

  Retrieves the CBOR integer value that `value` points to and stores it in \a result. If the iterator `value` does not point to an integer value, the behavior is undefined, so checking with `cbor_value_get_type` or with cbor_value_is_integer is recommended.

  **Форма вызова:**

  ```lm2
  document\binary\tinycbor\cbor_value_get_int_checked(value := input_value; result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cborparser.c:828](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L828) · [cbor.h:451](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L451)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_15184935148ab459).

- [`document\binary\cbor_value_get_raw_integer`](../../docs/core_catalog/bindings/document.lm2#L14832)

  **Форма вызова:**

  ```lm2
  document\binary\tinycbor\cbor_value_get_raw_integer(value := input_value; result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cbor.h:418](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L418)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_70abbdab3e416886).

- [`document\binary\cbor_value_get_uint64`](../../docs/core_catalog/bindings/document.lm2#L14838)

  **Форма вызова:**

  ```lm2
  document\binary\tinycbor\cbor_value_get_uint64(value := input_value; result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cbor.h:425](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L425)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_466b0b88fb304026).

- [`document\binary\cmp_read_bool`](../../docs/core_catalog/bindings/document.lm2#L1630)

  Reads a boolean from the backend

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_bool(ctx := input_ctx; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:287](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L287) · [cmp.h:288](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L288)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_84d40b2abdd0f6e5).

- [`document\binary\cmp_read_bool_as_u8`](../../docs/core_catalog/bindings/document.lm2#L2077)

  Reads a boolean as an unsigned char from the backend; this is useful if your application uses a different boolean type.

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_bool_as_u8(ctx := input_ctx; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:290](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L290) · [cmp.h:294](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_83de7996539440de).

- [`document\binary\cmp_read_decimal`](../../docs/core_catalog/bindings/document.lm2#L2135)

  Reads a floating point value (either single or double-precision) from the backend

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_decimal(ctx := input_ctx; d := input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:276](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L276) · [cmp.h:281](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_cd203e526f8457d0).

- [`document\binary\cmp_read_double`](../../docs/core_catalog/bindings/document.lm2#L2141)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_double(ctx := input_ctx; d := input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:484](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L484)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3d74fceccddab0d3).

- [`document\binary\cmp_read_float`](../../docs/core_catalog/bindings/document.lm2#L2153)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_float(ctx := input_ctx; f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:483](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L483)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_91e58b5bb6d7beff).

- [`document\binary\cmp_read_int`](../../docs/core_catalog/bindings/document.lm2#L1709)

  Reads a signed integer that fits inside a signed int

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_int(ctx := input_ctx; i := input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:252](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L252) · [cmp.h:253](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3514fd0c28e1008c).

- [`document\binary\cmp_read_integer`](../../docs/core_catalog/bindings/document.lm2#L1728)

  Reads a signed integer

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_integer(ctx := input_ctx; d := input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:258](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L258) · [cmp.h:259](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_1b54c8c3fd10a8d6).

- [`document\binary\cmp_read_s16`](../../docs/core_catalog/bindings/document.lm2#L1689)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_s16(ctx := input_ctx; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:472](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L472)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_27a175e70d4ebdf1).

- [`document\binary\cmp_read_s32`](../../docs/core_catalog/bindings/document.lm2#L1715)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_s32(ctx := input_ctx; i := input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:473](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L473)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_cbc8f9742152c0c4).

- [`document\binary\cmp_read_s64`](../../docs/core_catalog/bindings/document.lm2#L1746)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_s64(ctx := input_ctx; l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:474](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_0d3ffc3d55f93dea).

- [`document\binary\cmp_read_s8`](../../docs/core_catalog/bindings/document.lm2#L1771)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_s8(ctx := input_ctx; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:471](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L471)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_0b04e0e93a8b6347).

- [`document\binary\cmp_read_u16`](../../docs/core_catalog/bindings/document.lm2#L1973)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_u16(ctx := input_ctx; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:478](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L478)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_1b61211407a14d2e).

- [`document\binary\cmp_read_u32`](../../docs/core_catalog/bindings/document.lm2#L1992)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_u32(ctx := input_ctx; i := input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:479](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L479)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_1445d21b573fe3c2).

- [`document\binary\cmp_read_u64`](../../docs/core_catalog/bindings/document.lm2#L2044)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_u64(ctx := input_ctx; l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:480](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L480)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_f8486ef0446b8ffb).

- [`document\binary\cmp_read_u8`](../../docs/core_catalog/bindings/document.lm2#L2094)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_u8(ctx := input_ctx; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:477](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L477)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_40373d7d56baa04c).

- [`document\binary\cmp_read_uint`](../../docs/core_catalog/bindings/document.lm2#L1999)

  Reads an unsigned integer that fits inside an unsigned int

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_uint(ctx := input_ctx; i := input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:267](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L267) · [cmp.h:268](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_c2464ea62f5b12dc).

- [`document\binary\cmp_read_uinteger`](../../docs/core_catalog/bindings/document.lm2#L2056)

  Reads an unsigned integer

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_uinteger(ctx := input_ctx; u := input_u)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:273](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L273) · [cmp.h:274](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L274)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2392dc9b597689fa).

- [`document\binary\mpack_expect_bool`](../../docs/core_catalog/bindings/document.lm2#L5964)

  Reads a boolean.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_bool(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:580](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L580) · [mpack-expect.h:585](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L585)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f7b8a7cc8e78cdb5).

- [`document\binary\mpack_expect_double`](../../docs/core_catalog/bindings/document.lm2#L6150)

  Reads a number, returning the value as a double. The underlying value can be an integer, float or double; the value is converted to a double.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_double(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:163](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L163) · [mpack-expect.h:172](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0c1f15de022dd6ca).

- [`document\binary\mpack_expect_double_range`](../../docs/core_catalog/bindings/document.lm2#L4390)

  Reads a number, ensuring that it falls within the given range and returning the value as a double. The underlying value can be an integer, float or double; the value is converted to a double.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_double_range(reader := input_reader; min_value := input_min_value; max_value := input_max_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:475](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L475) · [mpack-expect.h:485](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L485)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_014fbbff67a8ec84).

- [`document\binary\mpack_expect_double_strict`](../../docs/core_catalog/bindings/document.lm2#L6157)

  Reads a double. The underlying value must be a float or double, not an integer. This ensures no loss of precision can occur.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_double_strict(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:186](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L186) · [mpack-expect.h:192](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_3d75b5d0d87914cc).

- [`document\binary\mpack_expect_float`](../../docs/core_catalog/bindings/document.lm2#L6168)

  Reads a number, returning the value as a float. The underlying value can be an integer, float or double; the value is converted to a float.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_float(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:150](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L150) · [mpack-expect.h:159](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5c7c5c8dc24cefdd).

- [`document\binary\mpack_expect_float_range`](../../docs/core_catalog/bindings/document.lm2#L4406)

  Reads a number, ensuring that it falls within the given range and returning the value as a float. The underlying value can be an integer, float or double; the value is converted to a float.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_float_range(reader := input_reader; min_value := input_min_value; max_value := input_max_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:461](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L461) · [mpack-expect.h:471](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L471)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_037a3434d1c147ad).

- [`document\binary\mpack_expect_float_strict`](../../docs/core_catalog/bindings/document.lm2#L6175)

  Reads a float. The underlying value must be a float, not a double or an integer. This ensures no loss of precision can occur.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_float_strict(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:176](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L176) · [mpack-expect.h:182](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d4af8c0353aa4bdd).

### Строки, байты и специальные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `ctx`, `reader`, `pUInBuf`, `it` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `pDecodedItem`, `value`, `pItem`, `result` | Места для прочитанного элемента или типизированного результата. QCBOR заполняет их при успешном чтении; состояние ошибки хранится в его контексте. |
| `pDateString`, `pBytes`, `pText`, `pBstr`, `pURI`, `pUUID` | Диапазон байтов/текста, вложенный CBOR или место для мантиссы. Представления диапазонов содержат адрес и длину; отдельный MantissaBuffer предоставляет память для результата. |
| `uTagRequirement`, `count` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `size`, `data`, `maxsize`, `buf`, `length` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |

- [`document\binary\QCBORDecode_GetBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L9903)

  Decode the next item as a UUID.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBinaryUUID(pCtx := input_pCtx; uTagRequirement := input_uTagRequirement; pUUID := input_pUUID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1913](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1913) · [qcbor_spiffy_decode.h:1932](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1932)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_87927bc4249dc322).

- [`document\binary\QCBORDecode_GetByteString`](../../docs/core_catalog/bindings/document.lm2#L10223)

  Decode the next item as a byte string

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetByteString(pCtx := input_pCtx; pBytes := input_pBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:460](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L460) · [qcbor_spiffy_decode.h:474](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_cef7cbad33ab23d6).

- [`document\binary\QCBORDecode_GetDateString`](../../docs/core_catalog/bindings/document.lm2#L9844)

  Decode the next item as a date string.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDateString(pCtx := input_pCtx; uTagRequirement := input_uTagRequirement; pDateString := input_pDateString)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1230](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1230) · [qcbor_spiffy_decode.h:1249](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1249)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_112f698b009792ed).

- [`document\binary\QCBORDecode_GetDaysString`](../../docs/core_catalog/bindings/document.lm2#L9855)

  Decode the next item as a date-only string.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDaysString(pCtx := input_pCtx; uTagRequirement := input_uTagRequirement; pDateString := input_pDateString)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1266](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1266) · [qcbor_spiffy_decode.h:1285](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1285)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1844462dfbdf800a).

- [`document\binary\QCBORDecode_GetEpochDate`](../../docs/core_catalog/bindings/document.lm2#L9980)

  Decode the next item as an epoch date.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDate(pCtx := input_pCtx; uTagRequirement := input_uTagRequirement; pnTime := input_pnTime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:4743](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4743) · [qcbor_spiffy_decode.h:1302](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1302)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_40416f53ff21db76).

- [`document\binary\QCBORDecode_GetEpochDays`](../../docs/core_catalog/bindings/document.lm2#L9957)

  Decode the next item as an days-count epoch date.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDays(pCtx := input_pCtx; uTagRequirement := input_uTagRequirement; pnDays := input_pnDays)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:4839](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4839) · [qcbor_spiffy_decode.h:1363](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1363)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_5fc43eeaea282276).

- [`document\binary\QCBORDecode_GetMIMEMessage`](../../docs/core_catalog/bindings/document.lm2#L9923)

  Decode the next item as a MIME message.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMIMEMessage(pCtx := input_pCtx; uTagRequirement := input_uTagRequirement; pMessage := input_pMessage; pbIsTag257 := input_pbIsTag257)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1861](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1861) · [qcbor_spiffy_decode.h:1893](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1893)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_4b045a9ddc743e7a).

- [`document\binary\QCBORDecode_GetNext`](../../docs/core_catalog/bindings/document.lm2#L10035)

  Preorder traversal like QCBORDecode_VGetNext() without use of internal error state.

  **Результат:** See error table of decoding errors set by QCBORDecode_VGetNext().

  This is the same as QCBORDecode_VGetNext() except it
  doesn't set the internal decoding error and will attempt to decode
  even if the decoder is in the error state.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNext(pCtx := input_pCtx; pDecodedItem := input_pDecodedItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:2701](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2701) · [qcbor_decode.h:982](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L982)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b0a224d1ec3e7b28).

- [`document\binary\QCBORDecode_GetNextWithTags`](../../docs/core_catalog/bindings/document.lm2#L10184)

  Deprecated -- Gets the next item including full list of tags for item.

  **Результат:** See return values for QCBORDecode_GetNext().

  QCBOR_ERR_TOO_MANY_TAGS  The size of `pTagList` is too small.

  This is retained for backwards compatibility. It is replaced by
  QCBORDecode_GetNthTag() which also returns all the tags that have
  been decoded.

  This is not backwards compatibile in two ways. First, it is limited
  to `QCBOR_MAX_TAGS_PER_ITEM` items whereas previously it was
  unlimited. Second, it will not inlucde the tags that QCBOR decodes
  internally.

  This works the same as QCBORDecode_GetNext() except that it also
  returns the list of tags for the data item in `pTagList.`

  The 0th tag returned here is the one furthest from the data
  item. This is opposite the order for QCBORDecode_GetNthTag().

  CBOR has no upper bound or limit on the number of tags that can be
  associated with a data item but in practice the number of tags on
  an item will usually be small. This will return @ref
  QCBOR_ERR_TOO_MANY_TAGS if the array in `pTagList` is too small to
  hold all the tags for the item.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNextWithTags(pCtx := input_pCtx; pDecodedItem := input_pDecodedItem; pTagList := input_pTagList)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:2779](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2779) · [qcbor_decode.h:1587](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1587)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_cb8e2c52bfe288b2).

- [`document\binary\QCBORDecode_GetNthTag`](../../docs/core_catalog/bindings/document.lm2#L8980)

  Returns the tag numbers for an item.

  **Результат:** The nth tag number or CBOR_TAG_INVALID64.

  When QCBOR decodes an item that is a tag, it will fully decode tags
  it is able to. Tags that it is unable to process are put in a list
  in the QCBORItem.

  Tags nest. Here the tag with index 0 has the data item as its content. The
  tag with index 1 has the tag at index 0 has its content and so forth.

  Deep tag nesting is rare so this implementation imposes a limit of

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNthTag(pCtx := input_pCtx; pItem := input_pItem; uIndex := input_uIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:2898](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2898) · [qcbor_decode.h:1129](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1129)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d5ae757195ca7bc1).

- [`document\binary\QCBORDecode_GetNthTagOfLast`](../../docs/core_catalog/bindings/document.lm2#L8281)

  Returns the tag numbers for last-decoded item.

  **Результат:** The nth tag number or CBOR_TAG_INVALID64.

  This returns tags of the most recently decoded item.  See
  QCBORDecode_GetNthTag(). This is particularly of use for spiffy
  decode functions that don't return a `QCBORItem`.

  This does not work for QCBORDecode_GetNext(),
  QCBORDecode_PeekNext(), QCBORDecode_VPeekNext() or
  QCBORDecode_VGetNextConsume() but these all return a

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNthTagOfLast(pCtx := input_pCtx; uIndex := input_uIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:2925](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2925) · [qcbor_decode.h:1166](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1166)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_cc95a573f602c605).

- [`document\binary\QCBORDecode_GetNull`](../../docs/core_catalog/bindings/document.lm2#L13195)

  Decode the next item as a null.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNull(pCtx := input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1154](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1154) · [qcbor_spiffy_decode.h:1165](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1165)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_db2cb44ee7e57ee0).

- [`document\binary\QCBORDecode_GetSimple`](../../docs/core_catalog/bindings/document.lm2#L10292)

  Decode the next item as a CBOR simple value.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetSimple(pCtx := input_pCtx; puSimpleValue := input_puSimpleValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:4653](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4653) · [qcbor_spiffy_decode.h:1199](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1199)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9fda14ebdc9eacf6).

- [`document\binary\QCBORDecode_GetTextString`](../../docs/core_catalog/bindings/document.lm2#L10236)

  Decode the next item as a text string.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetTextString(pCtx := input_pCtx; pText := input_pText)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:488](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L488) · [qcbor_spiffy_decode.h:504](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L504)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c752c68d97cb1a7c).

- [`document\binary\QCBORDecode_GetURI`](../../docs/core_catalog/bindings/document.lm2#L9887)

  Decode the next item as a URI.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetURI(pCtx := input_pCtx; uTagRequirement := input_uTagRequirement; pURI := input_pURI)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1715](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1715) · [qcbor_spiffy_decode.h:1734](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1734)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c29ae75e9a8d8d5a).

- [`document\binary\QCBORDecode_GetUndefined`](../../docs/core_catalog/bindings/document.lm2#L13202)

  Decode the next item as a CBOR "undefined" item.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUndefined(pCtx := input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1176](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1176) · [qcbor_spiffy_decode.h:1188](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1188)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7d2eb9efd5c3f890).

- [`document\binary\QCBORDecode_IsTagged`](../../docs/core_catalog/bindings/document.lm2#L9002)

  Deprecated -- Determine if a CBOR item is a particular tag.

  **Результат:** true if it was tagged, false if not.

  See QCBORDecode_GetNext() for the main description of tag
  handling. For tags that are not fully decoded a bit corresponding
  to the tag is set in in `uTagBits` in the `QCBORItem`. The
  particular bit depends on an internal mapping table. This function
  checks for set bits against the mapping table.

  Typically, a protocol implementation just wants to know if a
  particular tag is present. That is what this provides. To get the
  full list of tags on a data item, see
  QCBORDecode_GetNextWithTags().

  Also see QCBORDecode_SetCallerConfiguredTagList() for the means to
  add new tags to the internal list so they can be checked for with
  this function.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_IsTagged(pCtx := input_pCtx; pItem := input_pItem; uTag := input_uTag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:2822](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2822) · [qcbor_decode.h:1556](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1556)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_571879618416c0c7).

- [`document\binary\QCBORDecode_PeekNext`](../../docs/core_catalog/bindings/document.lm2#L10043)

  Get the next data item without consuming it without use of internal error state.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_PeekNext(pCtx := input_pCtx; pDecodedItem := input_pDecodedItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:2717](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2717) · [qcbor_decode.h:1052](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1052)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f87265f93f97a317).

- [`document\binary\QCBORDecode_Private_GetMIME`](../../docs/core_catalog/bindings/document.lm2#L8312)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetMIME(uTagRequirement := input_uTagRequirement; pItem := input_pItem; pMessage := input_pMessage; pbIsTag257 := input_pbIsTag257)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:2173](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2173) · [qcbor_spiffy_decode.h:2175](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2175)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_302e9db6f3f24ce6).

- [`document\binary\QCBORDecode_Private_GetTaggedString`](../../docs/core_catalog/bindings/document.lm2#L8366)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetTaggedString(pCtx := input_pCtx; TagSpec := input_TagSpec; pBstr := input_pBstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:2151](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2151) · [qcbor_spiffy_decode.h:2153](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2153)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f0cecab83943d12d).

- [`document\binary\QCBORDecode_SetCallerConfiguredTagList`](../../docs/core_catalog/bindings/document.lm2#L9015)

  Deprecated -- Configure list of caller-selected tags to be recognized.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_SetCallerConfiguredTagList(pCtx := input_pCtx; pTagList := input_pTagList)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:694](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L694) · [qcbor_decode.h:1542](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1542)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0167fbf710a5c6d6).

- [`document\binary\QCBORDecode_VGetNext`](../../docs/core_catalog/bindings/document.lm2#L10054)

  Get the next item (integer, byte string, array...) in the preorder traversal of the CBOR tree.

  **Пример из документации:**

  ```c
  Data Item           Nesting Level
  integer                     0
  byte string                 0
  ```

  Example included in the pinned source documentation; not executed here.

  Источник: [qcbor_decode.c:2762](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2762) · [qcbor_decode.h:799](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L799)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0abfc7e49af93ae4).

- [`document\binary\QCBORDecode_VGetNextConsume`](../../docs/core_catalog/bindings/document.lm2#L10061)

  Get the next item, fully consuming it if it is a map or array.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_VGetNextConsume(pCtx := input_pCtx; pDecodedItem := input_pDecodedItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:3199](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3199) · [qcbor_decode.h:999](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L999)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d45699224b6002f6).

- [`document\binary\QCBORDecode_VPeekNext`](../../docs/core_catalog/bindings/document.lm2#L10074)

  Get the next data item without consuming it.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_VPeekNext(pCtx := input_pCtx; pDecodedItem := input_pDecodedItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:2735](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2735) · [qcbor_decode.h:1025](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1025)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a3fcb4a007d8fc69).

- [`document\binary\UsefulInputBuf_GetByte`](../../docs/core_catalog/bindings/document.lm2#L13452)

  Get a byte out of the input buffer.

  **Результат:** The byte.

  This consumes 1 byte from the input buffer, returns it and advances
  the position cursor by 1.

  If there is not 1 byte in the buffer, 0 will be returned for the
  byte and the error state is entered. To know if the 0 returned was
  in error or the real value, the error state must be checked.  If
  possible, put this off until all values are retrieved to have
  smaller and simpler code, but if not possible
  UsefulInputBuf_GetError() can be called. Also, in the error state
  UsefulInputBuf_GetBytes() returns `NULL` *or the `ptr` from
  UsefulInputBuf_GetUsefulBuf() is `NULL.`

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetByte(pUInBuf := input_pUInBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:1598](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1598) · [UsefulBuf.h:1617](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1617)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b5256344326e9b1d).

- [`document\binary\UsefulInputBuf_GetBytes`](../../docs/core_catalog/bindings/document.lm2#L12722)

  Get pointer to bytes out of the input buffer.

  **Результат:** Pointer to bytes.

  This consumes `uNum` bytes from the input buffer. This returns a
  pointer to the start of the `uNum` bytes.

  If there are not `uNum` bytes in the input buffer, `NULL` will be
  returned and the error state is entered.

  This advances the position cursor by `uNum` bytes.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetBytes(pUInBuf := input_pUInBuf; uNum := input_uNum)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.c:448](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L448) · [UsefulBuf.h:1560](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1560)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2af1126e5036cbb9).

- [`document\binary\base64_decode_binary`](../../docs/core_catalog/bindings/document.lm2#L543)

  Decode an EBCDIC string to plain text

  **Результат:** the length of the plain text string

  **Форма вызова:**

  ```lm2
  document\binary\apr_util\base64_decode_binary(plain_dst := input_plain_dst; coded_src := input_coded_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_base64.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L99) · [apr_base64.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_998d539a33ca6761).

- [`document\binary\cbor_value_get_byte_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L14636)

  **Форма вызова:**

  ```lm2
  document\binary\tinycbor\cbor_value_get_byte_string_chunk(value := input_value; bufferptr := input_bufferptr; len := input_len; next := input_next)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cbor.h:555](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L555)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_745d8feb8134ec17).

- [`document\binary\cbor_value_get_next_byte`](../../docs/core_catalog/bindings/document.lm2#L14479)

  **Форма вызова:**

  ```lm2
  document\binary\tinycbor\cbor_value_get_next_byte(it := input_it)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cbor.h:362](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L362)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_50ebc140b4cc9e85).

- [`document\binary\cbor_value_get_simple_type`](../../docs/core_catalog/bindings/document.lm2#L14850)

  **Форма вызова:**

  ```lm2
  document\binary\tinycbor\cbor_value_get_simple_type(value := input_value; result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cbor.h:403](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L403)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_b5abf7e95ffd8633).

- [`document\binary\cbor_value_get_string_chunk_size`](../../docs/core_catalog/bindings/document.lm2#L14933)

  **Форма вызова:**

  ```lm2
  document\binary\tinycbor\cbor_value_get_string_chunk_size(value := input_value; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cbor.h:520](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L520)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_2346d1c8bc5f4324).

- [`document\binary\cbor_value_get_string_length`](../../docs/core_catalog/bindings/document.lm2#L14965)

  **Форма вызова:**

  ```lm2
  document\binary\tinycbor\cbor_value_get_string_length(value := input_value; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cbor.h:473](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L473)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_c2df0e994bc29db2).

- [`document\binary\cbor_value_get_tag`](../../docs/core_catalog/bindings/document.lm2#L14772)

  **Форма вызова:**

  ```lm2
  document\binary\tinycbor\cbor_value_get_tag(value := input_value; result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cbor.h:459](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L459)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_475fe9fe7f66dbfe).

- [`document\binary\cbor_value_get_text_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L14685)

  **Форма вызова:**

  ```lm2
  document\binary\tinycbor\cbor_value_get_text_string_chunk(value := input_value; bufferptr := input_bufferptr; len := input_len; next := input_next)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cbor.h:549](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_7bd60831b10373ad).

- [`document\binary\cmp_read_bin`](../../docs/core_catalog/bindings/document.lm2#L1617)

  Reads packed binary data from the backend

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_bin(ctx := input_ctx; data := input_data; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:308](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L308) · [cmp.h:309](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L309)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_7220f2a38690864d).

- [`document\binary\cmp_read_bin_size`](../../docs/core_catalog/bindings/document.lm2#L2018)

  Reads the size of packed binary data from the backend

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_bin_size(ctx := input_ctx; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:305](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L305) · [cmp.h:306](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_84ad69c964891e61).

- [`document\binary\cmp_read_ext`](../../docs/core_catalog/bindings/document.lm2#L1923)

  Reads an extended type from the backend

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_ext(ctx := input_ctx; type := input_type; size := input_size; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:320](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L320) · [cmp.h:321](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_8a0537806914a32c).

- [`document\binary\cmp_read_ext16`](../../docs/core_catalog/bindings/document.lm2#L1884)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_ext16(ctx := input_ctx; type := input_type; size := input_size; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:501](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L501)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2bb7e4a7d205b27a).

- [`document\binary\cmp_read_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1868)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_ext16_marker(ctx := input_ctx; type := input_type; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:500](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L500)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_b59c60a9923f76a9).

- [`document\binary\cmp_read_ext32`](../../docs/core_catalog/bindings/document.lm2#L1931)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_ext32(ctx := input_ctx; type := input_type; size := input_size; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:503](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L503)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_129ac3d148b97f9c).

- [`document\binary\cmp_read_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L1898)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_ext32_marker(ctx := input_ctx; type := input_type; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:502](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3cee855ee91387f2).

- [`document\binary\cmp_read_ext8`](../../docs/core_catalog/bindings/document.lm2#L1961)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_ext8(ctx := input_ctx; type := input_type; size := input_size; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:499](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L499)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_60f435cd58d7a79c).

- [`document\binary\cmp_read_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1945)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_ext8_marker(ctx := input_ctx; type := input_type; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:498](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L498)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_54b7c40f758854bd).

- [`document\binary\cmp_read_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L1906)

  Reads the extended type's marker from the backend

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_ext_marker(ctx := input_ctx; type := input_type; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:317](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L317) · [cmp.h:318](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_fef7bf9cb72772a6).

- [`document\binary\cmp_read_fixext1`](../../docs/core_catalog/bindings/document.lm2#L1826)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_fixext1(ctx := input_ctx; type := input_type; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:488](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2926223a009f50f0).

- [`document\binary\cmp_read_fixext16`](../../docs/core_catalog/bindings/document.lm2#L1833)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_fixext16(ctx := input_ctx; type := input_type; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:496](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L496)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_8f2b5e983bb08fc5).

- [`document\binary\cmp_read_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1788)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_fixext16_marker(ctx := input_ctx; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:495](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L495)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_a90b7bcad1e71f92).

- [`document\binary\cmp_read_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L1794)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_fixext1_marker(ctx := input_ctx; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:487](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L487)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d079766e66ff1e7e).

- [`document\binary\cmp_read_fixext2`](../../docs/core_catalog/bindings/document.lm2#L1840)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_fixext2(ctx := input_ctx; type := input_type; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:490](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L490)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_7ba8c85e586a504e).

- [`document\binary\cmp_read_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L1800)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_fixext2_marker(ctx := input_ctx; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:489](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L489)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_849012147dd26c29).

- [`document\binary\cmp_read_fixext4`](../../docs/core_catalog/bindings/document.lm2#L1847)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_fixext4(ctx := input_ctx; type := input_type; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:492](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L492)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_6b913f724dc83d07).

- [`document\binary\cmp_read_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L1806)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_fixext4_marker(ctx := input_ctx; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:491](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L491)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2e2daa0b1e32d56f).

- [`document\binary\cmp_read_fixext8`](../../docs/core_catalog/bindings/document.lm2#L1854)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_fixext8(ctx := input_ctx; type := input_type; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:494](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L494)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_a53d847888eb325b).

- [`document\binary\cmp_read_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1812)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_fixext8_marker(ctx := input_ctx; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:493](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L493)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2e4ec09e597106dd).

- [`document\binary\cmp_read_nil`](../../docs/core_catalog/bindings/document.lm2#L2180)

  "Reads" (more like "skips") a NULL value from the backend

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_nil(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:284](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L284) · [cmp.h:285](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3a911def11096667).

- [`document\binary\cmp_read_str`](../../docs/core_catalog/bindings/document.lm2#L2122)

  Reads a string from the backend; according to the spec, the string's data ought to be encoded using UTF-8,

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_str(ctx := input_ctx; data := input_data; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:299](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L299) · [cmp.h:303](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_504de11b9f9bc047).

- [`document\binary\cmp_read_str_size`](../../docs/core_catalog/bindings/document.lm2#L2032)

  Reads a string's size from the backend

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_str_size(ctx := input_ctx; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:296](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L296) · [cmp.h:297](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L297)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_9bb4d90b6f6703fd).

- [`document\binary\mpack_done_bin`](../../docs/core_catalog/bindings/document.lm2#L6227)

  mpack_done_bin(mpack_reader_t* reader)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_done_bin(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-reader.h:787](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L787) · [mpack-reader.h:794](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L794)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_76e486aef97526b1).

- [`document\binary\mpack_done_ext`](../../docs/core_catalog/bindings/document.lm2#L6233)

  mpack_done_ext(mpack_reader_t* reader)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_done_ext(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-reader.h:799](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L799) · [mpack-reader.h:808](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L808)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d9269ae8662241ac).

- [`document\binary\mpack_done_str`](../../docs/core_catalog/bindings/document.lm2#L6245)

  mpack_done_str(mpack_reader_t* reader)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_done_str(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-reader.h:776](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L776) · [mpack-reader.h:783](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L783)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8d5c5547070ece5b).

- [`document\binary\mpack_expect_bin`](../../docs/core_catalog/bindings/document.lm2#L6089)

  Reads the start of a binary blob, returning its size in bytes.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_bin(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:1093](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1093) · [mpack-expect.h:1102](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1102)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_61ba915b28277fbb).

- [`document\binary\mpack_expect_bin_alloc`](../../docs/core_catalog/bindings/document.lm2#L4897)

  Reads a binary blob with the given total maximum size, allocating storage for it.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_bin_alloc(reader := input_reader; maxsize := input_maxsize; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:1161](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1161) · [mpack-expect.h:1164](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1164)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4bec8d8708d6a29a).

- [`document\binary\mpack_expect_bin_buf`](../../docs/core_catalog/bindings/document.lm2#L4615)

  Reads a binary blob into the given buffer, returning its size in bytes.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_bin_buf(reader := input_reader; buf := input_buf; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:1140](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1140) · [mpack-expect.h:1147](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1147)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_80f6b11f7740e8a4).

- [`document\binary\mpack_expect_bin_max`](../../docs/core_catalog/bindings/document.lm2#L4235)

  Reads the start of a binary blob, raising an error if its length is not at most the given number of bytes.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_bin_max(reader := input_reader; maxsize := input_maxsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:1104](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1104) · [mpack-expect.h:1115](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1115)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9df0f8b5a44253a4).

- [`document\binary\mpack_expect_bin_size`](../../docs/core_catalog/bindings/document.lm2#L4177)

  Reads the start of a binary blob, raising an error if its length is not exactly the given number of bytes.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_bin_size(reader := input_reader; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:1124](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1124) · [mpack-expect.h:1135](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1135)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cda85440eb3820c2).

- [`document\binary\mpack_expect_bin_size_buf`](../../docs/core_catalog/bindings/document.lm2#L4578)

  Reads a binary blob with the exact given size into the given buffer.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_bin_size_buf(reader := input_reader; buf := input_buf; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:1149](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1149) · [mpack-expect.h:1159](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1159)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0d3fce4a8d03949e).

- [`document\binary\mpack_expect_cstr`](../../docs/core_catalog/bindings/document.lm2#L4628)

  Reads a string into the given buffer, ensures it has no null bytes, and adds a null-terminator at the end.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_cstr(reader := input_reader; buf := input_buf; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:1010](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1010) · [mpack-expect.h:1017](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1017)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_091135d7919d9047).

- [`document\binary\mpack_expect_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L4827)

  Reads a string with the given total maximum size (including space for a null-terminator), allocates storage for it, ensures it has no null-bytes, and adds a null-terminator at the end. You assume ownership of the returned pointer if reading succeeds.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_cstr_alloc(reader := input_reader; maxsize := input_maxsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:1033](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1033) · [mpack-expect.h:1045](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1045)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_41830da222113804).

- [`document\binary\mpack_expect_cstr_match`](../../docs/core_catalog/bindings/document.lm2#L3935)

  Reads a string, ensuring it exactly matches the given null-terminated string.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_cstr_match(reader := input_reader; cstr := input_cstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:1072](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1072) · [mpack-expect.h:1079](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1079)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0bd03dc4b30e7eec).

- [`document\binary\mpack_expect_ext`](../../docs/core_catalog/bindings/document.lm2#L4475)

  Reads the start of an extension blob, returning its size in bytes and placing the type into `type.`

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_ext(reader := input_reader; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:1176](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1176) · [mpack-expect.h:1200](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1200)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a8726fbcbe222ffa).

- [`document\binary\mpack_expect_ext_alloc`](../../docs/core_catalog/bindings/document.lm2#L4540)

  Reads an extension blob with the given total maximum size, allocating storage for it, and placing the type into `type.`

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_ext_alloc(reader := input_reader; type := input_type; maxsize := input_maxsize; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:1296](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1296) · [mpack-expect.h:1318](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1318)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4361cac24b2e205b).

- [`document\binary\mpack_expect_ext_buf`](../../docs/core_catalog/bindings/document.lm2#L4522)

  Reads an extension blob into the given buffer, returning its size in bytes and placing the type into `type.`

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_ext_buf(reader := input_reader; type := input_type; buf := input_buf; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:1270](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1270) · [mpack-expect.h:1292](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1292)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fc65c45bc0a16276).

- [`document\binary\mpack_expect_ext_max`](../../docs/core_catalog/bindings/document.lm2#L4505)

  Reads the start of an extension blob, raising an error if its length is not at most the given number of bytes and placing the type into `type.`

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_ext_max(reader := input_reader; type := input_type; maxsize := input_maxsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:1202](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1202) · [mpack-expect.h:1228](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1228)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_48979184e1fc201f).

- [`document\binary\mpack_expect_ext_size`](../../docs/core_catalog/bindings/document.lm2#L4490)

  Reads the start of an extension blob, raising an error if its length is not exactly the given number of bytes and placing the type into `type.`

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_ext_size(reader := input_reader; type := input_type; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:1237](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1237) · [mpack-expect.h:1263](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1263)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_35c52940cbb864c7).

<a id="example-capi_d5ae757195ca7bc1"></a>
#### Шаблон вызова: `document\binary\QCBORDecode_GetNthTag`

Декодирование CBOR D9 03 E8 01 и получение тега 1000 целочисленного элемента 1.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @c.QCBORDecodeContext: pCtx
        c.lmx_storage_extra_qcbor_readonly_QCBORItem_ce5ac15546: pItem
        c.uint32_t: uIndex
        return: c.uint64_t
        run:
            return: document\binary\QCBORDecode_GetNthTag(pCtx := pCtx; pItem := pItem; uIndex := uIndex)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `pCtx` | A live QCBORDecodeContext initialized for normal decoding over bytes 0xd9,0x03,0xe8,0x01, after one successful QCBORDecode_GetNext. |
| `pItem` | The successfully decoded QCBORItem carrying integer value 1 and its unprocessed tag. |
| `uIndex` | `0` — Index of the innermost retained tag. |

Условия этого примера:

- Tag support must be enabled; do not compile this test with QCBOR_DISABLE_TAGS.
- Keep the decode context and decoded item paired; large tag values can be mapped through context-owned state.
- The fixture owns the context, item and encoded bytes. Finish decoding and release any configured string allocator after the assertion.

Проверка ожидает нативный результат: `1000`.

[Пример LMX](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2#L57) · [Проверка LMX](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2#L72)

Статус исполнения проверок: `NOT_RUN`.

### Состояние, буферы и завершение

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `reader`, `ctx`, `pUInBuf`, `pUOutBuf`, `parser`, `it` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `pItem`, `value` | Места для прочитанного элемента или типизированного результата. QCBOR заполняет их при успешном чтении; состояние ошибки хранится в его контексте. |
| `pEncodedCBOR` | Диапазон байтов/текста, вложенный CBOR или место для мантиссы. Представления диапазонов содержат адрес и длину; отдельный MantissaBuffer предоставляет память для результата. |
| `max_value`, `min_value`, `uTagRequirement`, `count` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `length` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |

- [`document\binary\QCBORDecode_EndCheck`](../../docs/core_catalog/bindings/document.lm2#L13097)

  Tell whether cursor is at end of the input.

  **Результат:** Error code possibly indicating end of input.

  This returns the same as QCBORDecode_GetError() except that @ref
  QCBOR_ERR_NO_MORE_ITEMS is returned if the travseral cursor is at
  the end of the CBOR input bytes (not the end of an entered array or
  map).

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_EndCheck(pCtx := input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:3214](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3214) · [qcbor_decode.h:1113](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1113)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_68f759436cc20ed5).

- [`document\binary\QCBORDecode_GetAndResetError`](../../docs/core_catalog/bindings/document.lm2#L13116)

  Get and reset the decoding error.

  **Результат:** The decoding error.

  This returns the same as QCBORDecode_GetError() and also resets the
  error state to `QCBOR_SUCCESS`.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetAndResetError(pCtx := input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.h:1304](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1304) · [qcbor_decode.h:1314](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1314)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_437e63fdca1688e8).

- [`document\binary\QCBORDecode_GetArray`](../../docs/core_catalog/bindings/document.lm2#L10200)

  Get the encoded bytes that make up an array.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetArray(pCtx := input_pCtx; pItem := input_pItem; pEncodedCBOR := input_pEncodedCBOR)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:736](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L736) · [qcbor_spiffy_decode.h:779](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L779)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9fd894c50f7b67a4).

- [`document\binary\QCBORDecode_GetB64`](../../docs/core_catalog/bindings/document.lm2#L9785)

  Decode the next item as base64 encoded text.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64(pCtx := input_pCtx; uTagRequirement := input_uTagRequirement; pB64Text := input_pB64Text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1751](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1751) · [qcbor_spiffy_decode.h:1772](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1772)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_48275e1d7760fb04).

- [`document\binary\QCBORDecode_GetB64URL`](../../docs/core_catalog/bindings/document.lm2#L9797)

  Decode the next item as base64URL encoded text.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64URL(pCtx := input_pCtx; uTagRequirement := input_uTagRequirement; pB64Text := input_pB64Text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1788](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1788) · [qcbor_spiffy_decode.h:1809](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1809)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_8ec51c10b8f23db6).

- [`document\binary\QCBORDecode_GetError`](../../docs/core_catalog/bindings/document.lm2#L13131)

  Get the decoding error.

  **Результат:** The decoding error.

  Please see `Decode`-Errors-Overview "Decode Errors Overview".

  The returns the tracked internal error code. All decoding functions
  set the internal error except QCBORDecode_GetNext() and
  QCBORDecode_PeekNext().

  For many protocols it is only necessary to check the return code
  from QCBORDecode_Finish() at the end of all the decoding.  It is
  unnecessary to call this.

  For some protocols, the decoding sequence depends on the types,
  values or labels of data items. If so, this must be called before
  using decoded values to know the decode was a success and the
  type, value and label is valid.

  Some errors, like integer conversion overflow, date string format
  may not affect the flow of a protocol. The protocol decoder may
  wish to proceed even if they occur. In that case
  QCBORDecode_GetAndResetError() may be called after these data items
  are fetched.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetError(pCtx := input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.h:1273](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1273) · [qcbor_decode.h:1301](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1301)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d98dfc818f786412).

- [`document\binary\QCBORDecode_GetMap`](../../docs/core_catalog/bindings/document.lm2#L10209)

  Get the bytes that make up a map.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMap(pCtx := input_pCtx; pItem := input_pItem; pEncodedCBOR := input_pEncodedCBOR)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:881](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L881) · [qcbor_spiffy_decode.h:925](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L925)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3033a66d80253bbf).

- [`document\binary\QCBORDecode_GetRegex`](../../docs/core_catalog/bindings/document.lm2#L9871)

  Decode the next item as a regular expression.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetRegex(pCtx := input_pCtx; uTagRequirement := input_uTagRequirement; pRegex := input_pRegex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:1825](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1825) · [qcbor_spiffy_decode.h:1844](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1844)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9032818cd0eabe55).

- [`document\binary\QCBORDecode_Init`](../../docs/core_catalog/bindings/document.lm2#L8392)

  Initialize the CBOR decoder context.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_Init(pCtx := input_pCtx; EncodedCBOR := input_EncodedCBOR; nMode := input_nMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:652](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L652) · [qcbor_decode.h:666](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L666)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_65483e9b2ce7864a).

- [`document\binary\QCBORDecode_IsNotWellFormedError`](../../docs/core_catalog/bindings/document.lm2#L7827)

  Whether an error indicates non-well-formed CBOR.

  **Результат:** `true` if the error code indicates non-well-formed CBOR.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_IsNotWellFormedError(uErr := input_uErr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.h:1317](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1317) · [qcbor_decode.h:1324](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1324)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f90a71f4dabd3f9b).

- [`document\binary\QCBORDecode_IsUnrecoverableError`](../../docs/core_catalog/bindings/document.lm2#L7840)

  Whether a decoding error is recoverable.

  **Результат:** `true` if the error code indicates and uncrecoverable error.

  When an error is unrecoverable, no further decoding of the input is
  possible.  CBOR is a compact format with almost no redundancy so
  errors like incorrect lengths or array counts are
  unrecoverable. Unrecoverable errors also occur when implementation
  limits such as the limit on array and map nesting are encountered.
  When the built-in decoding of a tag like an epoch date encounters
  an error such as a data item of an unexpected type, this is also an
  unrecoverable error because the internal decoding doesn't try to
  decode everything in the tag.

  The unrecoverable errors are a range of the errors in

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_IsUnrecoverableError(uErr := input_uErr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.h:1327](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1327) · [qcbor_decode.h:1347](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1347)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7a39bb14e002db6a).

- [`document\binary\QCBORDecode_Private_GetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L9767)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetArrayOrMap(pCtx := input_pCtx; uType := input_uType; pItem := input_pItem; pEncodedCBOR := input_pEncodedCBOR)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_spiffy_decode.h:2274](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2274) · [qcbor_spiffy_decode.h:2276](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2276)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_56d2907f64f7d6f7).

- [`document\binary\QCBORDecode_Private_SearchAndGetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L10159)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_SearchAndGetArrayOrMap(pCtx := input_pCtx; pTarget := input_pTarget; pItem := input_pItem; pEncodedCBOR := input_pEncodedCBOR)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:3725](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3725) · [qcbor_spiffy_decode.h:2282](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2282)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_8203417f995bc9ca).

- [`document\binary\QCBORDecode_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L13143)

  Retrieve the undecoded input buffer.

  **Результат:** The input that was given to QCBORDecode_Init().

  A simple convenience method, should it be useful to get the original input back.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_RetrieveUndecodedInput(pCtx := input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.h:1260](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1260) · [qcbor_decode.h:1270](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1270)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_76ff5b7be265bff9).

- [`document\binary\QCBORDecode_Rewind`](../../docs/core_catalog/bindings/document.lm2#L13212)

  Reset traversal cursor to start of map, array, byte-string wrapped CBOR or start of input.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_Rewind(pCtx := input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:3259](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3259) · [qcbor_spiffy_decode.h:942](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L942)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ccbcbd1666b2789f).

- [`document\binary\QCBORDecode_SetError`](../../docs/core_catalog/bindings/document.lm2#L8329)

  Manually set error condition, or set user-defined error.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_SetError(pCtx := input_pCtx; uError := input_uError)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.h:1350](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1350) · [qcbor_decode.h:1371](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1371)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d11ccf369440d35e).

- [`document\binary\QCBORDecode_SetMemPool`](../../docs/core_catalog/bindings/document.lm2#L8424)

  Set up the MemPool string allocator for indefinite-length strings.

  **Результат:** Error if the MemPool was greater than `UINT32_MAX`
  or less than `QCBOR_DECODE_MIN_MEM_POOL_SIZE`.

  Indefinite-length strings (text and byte) cannot be decoded unless
  there is a string allocator configured. MemPool is a simple
  built-in string allocator that allocates bytes from a memory pool
  handed to it by calling this function.  The memory pool is just a
  pointer and length for some block of memory that is to be used for
  string allocation. It can come from the stack, heap or other.

  The memory pool must be `QCBOR_DECODE_MIN_MEM_POOL_SIZE` plus
  space for all the strings allocated.  There is no overhead per
  string allocated. A conservative way to size this buffer is to make
  it the same size as the CBOR being decoded plus @ref
  QCBOR_DECODE_MIN_MEM_POOL_SIZE.

  This memory pool is used for all indefinite-length strings that are
  text strings or byte strings, including strings used as labels.

  The pointers to strings in `QCBORItem` will point into the
  memory pool set here. They do not need to be individually
  freed. Just discard the buffer when they are no longer needed.

  If `bAllStrings` is set, then the size will be the overhead plus
  the space to hold **all** strings, definite and indefinite-length,
  value or label. The advantage of this is that after the decode is
  complete, the original memory holding the encoded CBOR does not
  need to remain valid.

  This simple allocator is not hard linked to the QCBOR decoder.
  Assuming dead-stripping of unused symbols is being performed, this
  simple allocator will not be linked in unless
  QCBORDecode_SetMemPool() is called.

  See also QCBORDecode_SetUpAllocator() to set up a custom allocator
  if this one isn't sufficient.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_SetMemPool(pCtx := input_pCtx; MemPool := input_MemPool; bAllStrings := input_bAllStrings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:3101](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3101) · [qcbor_decode.h:707](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L707)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d264ed79f438c7c1).

- [`document\binary\QCBORDecode_SetUpAllocator`](../../docs/core_catalog/bindings/document.lm2#L8352)

  Sets up a custom string allocator for indefinite-length strings

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_SetUpAllocator(pCtx := input_pCtx; pfAllocateFunction := input_pfAllocateFunction; pAllocateContext := input_pAllocateContext; bAllStrings := input_bAllStrings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:676](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L676) · [qcbor_decode.h:759](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L759)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_825025ca7b5c0f11).

- [`document\binary\QCBORDecode_Tell`](../../docs/core_catalog/bindings/document.lm2#L13157)

  Get the current traversal cursort offset in the input CBOR.

  **Результат:** The traversal cursor offset or `UINT32_MAX.`

  The position returned is always the start of the next item that
  would be next decoded with QCBORDecode_VGetNext(). The cursor
  returned may be at the end of the input in which case the next call
  to QCBORDecode_VGetNext() will result in the @ref
  QCBOR_ERR_NO_MORE_ITEMS. See also QCBORDecode_AtEnd().

  If the decoder is in error state from previous decoding,

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_Tell(pCtx := input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.h:1067](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1067) · [qcbor_decode.h:1110](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1110)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_41e3bf8a693424ba).

- [`document\binary\UsefulInputBuf_GetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L13513)

  Gets the input buffer length.

  **Результат:** The length of the input buffer.

  This returns the length of the input buffer set by
  UsefulInputBuf_Init() or UsefulInputBuf_SetBufferLength().

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetBufferLength(pUInBuf := input_pUInBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:1729](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1729) · [UsefulBuf.h:1739](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1739)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1c6121a2b0dd5203).

- [`document\binary\UsefulInputBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L13494)

  Get the error status.

  **Результат:** 0 if not in the error state, 1 if in the error state.

  This returns whether the `UsefulInputBuf` is in the
  error state or not.

  The error state is entered for one of these reasons:
  - Attempt to fetch data past the end of the buffer
  - Attempt to seek to a position past the end of the buffer
  - Attempt to get data from an uninitialized  or corrupt instance
  of `UsefulInputBuf`

  Once in the error state, it can only be cleared by calling
  UsefulInputBuf_Init().

  For many use cases, it is possible to only call this once after all
  the `UsefulInputBuf_GetXxxx`() calls have been made.  This is
  possible if no reference to the data returned are needed before the
  error state is checked.

  In some cases UsefulInputBuf_GetUsefulBuf() or
  UsefulInputBuf_GetBytes() can stand in for this because they return

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetError(pUInBuf := input_pUInBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:1697](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1697) · [UsefulBuf.h:1726](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1726)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2d0dbd661db758ed).

- [`document\binary\UsefulInputBuf_GetUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L12707)

  Get `UsefulBuf` out of the input buffer.

  **Результат:** A `UsefulBufC` with ptr and length of bytes consumed.

  This consumes `uNum` bytes from the input buffer and returns the
  pointer and length for them as a `UsefulBufC`. The length
  returned will always be `uNum.` The position cursor is advanced by

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetUsefulBuf(pUInBuf := input_pUInBuf; uNum := input_uNum)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:1579](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1579) · [UsefulBuf.h:1595](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1595)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6e946bb768439007).

- [`document\binary\UsefulInputBuf_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L13400)

  Retrieve the undecoded input buffer.

  **Результат:** The input that was given to UsefulInputBuf_Init().

  A simple convenience method, should it be useful to get the original input back.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_RetrieveUndecodedInput(pUInBuf := input_pUInBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:1767](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1767) · [UsefulBuf.h:1776](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1776)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_eaf8b62e34182793).

- [`document\binary\UsefulOutBuf_GetEndPosition`](../../docs/core_catalog/bindings/document.lm2#L13600)

  Returns position of end of data in the `UsefulOutBuf`.

  **Результат:** position of end of data.

  On a freshly initialized `UsefulOutBuf` with no data added, this
  will return 0. After 10 bytes have been added, it will return 10
  and so on.

  Generally, there is no need to call this for most uses of @ref
  UsefulOutBuf.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_GetEndPosition(pUOutBuf := input_pUOutBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:925](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L925) · [UsefulBuf.h:939](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L939)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3013db0c49bfb591).

- [`document\binary\UsefulOutBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L13579)

  Returns the current error status.

  **Результат:** 0 if all OK, 1 on error.

  This returns the error status since a call to either
  UsefulOutBuf_Reset() of UsefulOutBuf_Init().  Once a `UsefulOutBuf`
  goes into the error state, it will stay until one of those
  functions is called.

  Possible error conditions are:
  - bytes to be inserted will not fit
  - insertion point is out of buffer or past valid data
  - current position is off end of buffer (probably corrupted or uninitialized)
  - detect corruption / uninitialized by bad magic number

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_GetError(pUOutBuf := input_pUOutBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:1251](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1251) · [UsefulBuf.h:1269](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1269)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3e8da9021385465d).

- [`document\binary\UsefulOutBuf_GetOutPlace`](../../docs/core_catalog/bindings/document.lm2#L13538)

  Returns pointer and length of the output buffer not yet used.

  **Результат:** pointer and length of output buffer not used.

  This is an escape that allows the caller to write directly
  to the output buffer without any checks. This doesn't
  change the output buffer or state. It just returns a pointer
  and length of the bytes remaining.

  This is useful to avoid having the bytes to be added all
  in a contiguous buffer. Its use can save memory. A good
  example is in the COSE encrypt implementation where
  the output of the symmetric cipher can go directly
  into the output buffer, rather than having to go into
  an intermediate buffer.

  See UsefulOutBuf_Advance() which is used to tell
  UsefulOutBuf how much was written.

  Warning: this bypasses the buffer safety provided by
  UsefulOutBuf!

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_GetOutPlace(pUOutBuf := input_pUOutBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:1314](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1314) · [UsefulBuf.h:1340](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1340)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_10d674f84e16eeaa).

- [`document\binary\base64_decode`](../../docs/core_catalog/bindings/document.lm2#L557)

  Decode a string to plain text

  **Результат:** the length of the plain text string

  **Форма вызова:**

  ```lm2
  document\binary\apr_util\base64_decode(plain_dst := input_plain_dst; coded_src := input_coded_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_base64.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L91) · [apr_base64.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_a9549b41b334e9a4).

- [`document\binary\base64_decode_len`](../../docs/core_catalog/bindings/document.lm2#L517)

  Determine the maximum buffer length required to decode the plain text string given the encoded string.

  **Результат:** the maximum required buffer length for the plain text string

  **Форма вызова:**

  ```lm2
  document\binary\apr_util\base64_decode_len(coded_src := input_coded_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_base64.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L83) · [apr_base64.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_00006c3595fd9839).

- [`document\binary\cbor_parser_init_reader`](../../docs/core_catalog/bindings/document.lm2#L14981)

  **Форма вызова:**

  ```lm2
  document\binary\tinycbor\cbor_parser_init_reader(ops := input_ops; parser := input_parser; it := input_it; token := input_token)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cbor.h:356](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L356)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_f644a2459f438ebc).

- [`document\binary\cbor_value_get_array_length`](../../docs/core_catalog/bindings/document.lm2#L14953)

  **Форма вызова:**

  ```lm2
  document\binary\tinycbor\cbor_value_get_array_length(value := input_value; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cbor.h:570](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L570)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_f3637be11f866796).

- [`document\binary\cbor_value_get_map_length`](../../docs/core_catalog/bindings/document.lm2#L14959)

  **Форма вызова:**

  ```lm2
  document\binary\tinycbor\cbor_value_get_map_length(value := input_value; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cbor.h:583](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L583)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_8136ee58bd80c5ba).

- [`document\binary\cbor_value_get_type`](../../docs/core_catalog/bindings/document.lm2#L14488)

  **Форма вызова:**

  ```lm2
  document\binary\tinycbor\cbor_value_get_type(value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cbor.h:381](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L381)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_e5c03f8959c5fb01).

- [`document\binary\cmp_read_char`](../../docs/core_catalog/bindings/document.lm2#L1759)

  Reads a signed integer that fits inside a signed char

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_char(ctx := input_ctx; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:246](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L246) · [cmp.h:247](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_10dc3be6cc15a17a).

- [`document\binary\cmp_read_long`](../../docs/core_catalog/bindings/document.lm2#L1735)

  Reads a signed integer that fits inside a signed long

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_long(ctx := input_ctx; d := input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:255](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L255) · [cmp.h:256](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_66826444ede93677).

- [`document\binary\cmp_read_nfix`](../../docs/core_catalog/bindings/document.lm2#L1765)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_nfix(ctx := input_ctx; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:468](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L468)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_8f813f73ae5de48f).

- [`document\binary\cmp_read_object`](../../docs/core_catalog/bindings/document.lm2#L1643)

  Reads an object from the backend

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_object(ctx := input_ctx; obj := input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:323](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L323) · [cmp.h:324](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L324)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_a9b0ed096c10b257).

- [`document\binary\cmp_read_pfix`](../../docs/core_catalog/bindings/document.lm2#L2088)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_pfix(ctx := input_ctx; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:467](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L467)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_cec189b9f883e14b).

- [`document\binary\cmp_read_sfix`](../../docs/core_catalog/bindings/document.lm2#L1777)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_sfix(ctx := input_ctx; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:470](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L470)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_9f5da3766fb9eceb).

- [`document\binary\cmp_read_short`](../../docs/core_catalog/bindings/document.lm2#L1696)

  Reads a signed integer that fits inside a signed short

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_short(ctx := input_ctx; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:249](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L249) · [cmp.h:250](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L250)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d523b9e2044b9340).

- [`document\binary\cmp_read_uchar`](../../docs/core_catalog/bindings/document.lm2#L2101)

  Reads an unsigned integer that fits inside an unsigned char

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_uchar(ctx := input_ctx; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:261](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L261) · [cmp.h:262](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_92e1efb8f0fc47e9).

- [`document\binary\cmp_read_ufix`](../../docs/core_catalog/bindings/document.lm2#L2107)

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_ufix(ctx := input_ctx; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:476](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L476)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_c857101430b93cef).

- [`document\binary\cmp_read_ulong`](../../docs/core_catalog/bindings/document.lm2#L2063)

  Reads an unsigned integer that fits inside an unsigned long

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_ulong(ctx := input_ctx; u := input_u)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:270](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L270) · [cmp.h:271](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_ce937626b4f2408a).

- [`document\binary\cmp_read_ushort`](../../docs/core_catalog/bindings/document.lm2#L1980)

  Reads an unsigned integer that fits inside an unsigned short

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_read_ushort(ctx := input_ctx; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:264](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L264) · [cmp.h:265](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3565f87b8344c943).

- [`document\binary\mpack_discard`](../../docs/core_catalog/bindings/document.lm2#L6215)

  Reads and discards the next object. This will read and discard all contained data as well if it is a compound type.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_discard(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-reader.h:813](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L813) · [mpack-reader.h:817](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L817)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_46747a9af8028c51).

- [`document\binary\mpack_done_array`](../../docs/core_catalog/bindings/document.lm2#L6221)

  Finishes reading an array.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_done_array(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-reader.h:756](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L756) · [mpack-reader.h:761](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L761)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b5547c56cca24bd5).

- [`document\binary\mpack_done_map`](../../docs/core_catalog/bindings/document.lm2#L6239)

  mpack_done_map(mpack_reader_t* reader)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_done_map(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-reader.h:765](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L765) · [mpack-reader.h:772](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L772)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_aa81a29cab74ad25).

- [`document\binary\mpack_done_type`](../../docs/core_catalog/bindings/document.lm2#L4130)

  Finishes reading the given type.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_done_type(reader := input_reader; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-reader.h:742](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L742) · [mpack-reader.h:748](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L748)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_90826e0023519bcc).

- [`document\binary\mpack_expect_enum`](../../docs/core_catalog/bindings/document.lm2#L4015)

  Expects a string matching one of the strings in the given array, returning its array index.

  **Результат:** The index of the matched string, or `count` in case of error

  **Пример из документации:**

  ```c
  typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
  const char* fruits[] = {"apple", "banana", "orange"};

  fruit_t fruit = (fruit_t)mpack_expect_enum(reader, fruits, COUNT);
  ```

  Example included in the pinned source documentation; not executed here.

  Источник: [mpack-expect.h:1349](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1349) · [mpack-expect.h:1381](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1381)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a7aff0bee924c185).

- [`document\binary\mpack_expect_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L4025)

  Expects a string matching one of the strings in the given array returning its array index, or `count` if no strings match.

  **Результат:** The index of the matched string, or `count` if it does not
  match or an error occurs

  **Пример из документации:**

  ```c
  typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
  const char* fruits[] = {"apple", "banana", "orange"};

  fruit_t fruit = (fruit_t)mpack_expect_enum_optional(reader, fruits, COUNT);
  ```

  Example included in the pinned source documentation; not executed here.

  Источник: [mpack-expect.h:1383](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1383) · [mpack-expect.h:1416](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1416)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d666452d7ad60b87).

- [`document\binary\mpack_expect_false`](../../docs/core_catalog/bindings/document.lm2#L6251)

  Reads a boolean, raising `mpack_error_type` if its value is not `false.`

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_false(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:592](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L592) · [mpack-expect.h:595](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L595)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_1463c23e7fbfb69b).

- [`document\binary\mpack_expect_i16`](../../docs/core_catalog/bindings/document.lm2#L5974)

  Reads a 16-bit signed integer.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_i16(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:119](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L119) · [mpack-expect.h:127](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a3a6feee3452cf2c).

- [`document\binary\mpack_expect_i16_max`](../../docs/core_catalog/bindings/document.lm2#L3783)

  Reads a 16-bit signed integer, ensuring that it is at least zero and at most `max_value.`

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_i16_max(reader := input_reader; max_value := input_max_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:409](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L409) · [mpack-expect.h:418](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L418)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_87e689fb634e9887).

- [`document\binary\mpack_expect_i16_range`](../../docs/core_catalog/bindings/document.lm2#L3798)

  Reads a 16-bit signed integer, ensuring that it falls within the given range.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_i16_range(reader := input_reader; min_value := input_min_value; max_value := input_max_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:350](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L350) · [mpack-expect.h:358](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L358)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6047ed46ee3f45d2).

- [`document\binary\mpack_expect_i32`](../../docs/core_catalog/bindings/document.lm2#L5984)

  Reads a 32-bit signed integer.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_i32(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:129](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L129) · [mpack-expect.h:137](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_bb4ab89d1895a207).

- [`document\binary\mpack_expect_i32_max`](../../docs/core_catalog/bindings/document.lm2#L3811)

  Reads a 32-bit signed integer, ensuring that it is at least zero and at most `max_value.`

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_i32_max(reader := input_reader; max_value := input_max_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:422](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L422) · [mpack-expect.h:431](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L431)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9d4a18b8308423c7).

- [`document\binary\mpack_expect_i32_range`](../../docs/core_catalog/bindings/document.lm2#L3826)

  Reads a 32-bit signed integer, ensuring that it falls within the given range.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_i32_range(reader := input_reader; min_value := input_min_value; max_value := input_max_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:360](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L360) · [mpack-expect.h:368](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L368)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_667c1e9bbb335a78).

- [`document\binary\mpack_expect_i64`](../../docs/core_catalog/bindings/document.lm2#L5994)

  Reads a 64-bit signed integer.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_i64(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:139](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L139) · [mpack-expect.h:147](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_20876c501cd88a1d).

- [`document\binary\mpack_expect_i64_max`](../../docs/core_catalog/bindings/document.lm2#L3839)

  Reads a 64-bit signed integer, ensuring that it is at least zero and at most `max_value.`

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_i64_max(reader := input_reader; max_value := input_max_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:435](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L435) · [mpack-expect.h:444](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L444)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_1570642d089f3d89).

- [`document\binary\mpack_expect_i64_range`](../../docs/core_catalog/bindings/document.lm2#L3865)

  Reads a 64-bit signed integer, ensuring that it falls within the given range.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_i64_range(reader := input_reader; min_value := input_min_value; max_value := input_max_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:370](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L370) · [mpack-expect.h:378](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L378)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cb257899bf67ab6f).

- [`document\binary\mpack_expect_i8`](../../docs/core_catalog/bindings/document.lm2#L6010)

  Reads an 8-bit signed integer.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_i8(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:109](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L109) · [mpack-expect.h:117](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_506a0204980a8777).

- [`document\binary\mpack_expect_i8_max`](../../docs/core_catalog/bindings/document.lm2#L3878)

  Reads an 8-bit signed integer, ensuring that it is at least zero and at most `max_value.`

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_i8_max(reader := input_reader; max_value := input_max_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:396](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L396) · [mpack-expect.h:405](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L405)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_314b963af18503c1).

- [`document\binary\mpack_expect_i8_range`](../../docs/core_catalog/bindings/document.lm2#L3893)

  Reads an 8-bit signed integer, ensuring that it falls within the given range.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_expect_i8_range(reader := input_reader; min_value := input_min_value; max_value := input_max_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-expect.h:340](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L340) · [mpack-expect.h:348](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L348)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5a3e8af6a0752132).

- [`document\binary\QCBORDecode_Finish`](../../docs/core_catalog/bindings/document.lm2#L13108)

  Check that a decode completed successfully.

  **Результат:** The internal tracked decode error or `QCBOR_SUCCESS`.

  Please see `Decode`-Errors-Overview "Decode Errors Overview".

  This should always be called at the end of a decode to determine if
  it completed successfully.  For some protocols, checking the return
  value here may be the only error check necessary.

  This returns the internal tracked error if the decoder is in the
  error state, the same one returned by QCBORDecode_GetError().  This
  performs final checks at the end of the decode, and may also return

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_Finish(pCtx := input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:2881](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2881) · [qcbor_decode.h:1189](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1189)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c46dc32f0a97fc64).

- [`document\binary\QCBORDecode_PartialFinish`](../../docs/core_catalog/bindings/document.lm2#L10326)

  Return number of bytes consumed so far.

  **Результат:** The same as QCBORDecode_Finish();

  This is primarily for partially decoding CBOR sequences. It is the
  same as QCBORDecode_Finish() except it returns the number of bytes
  consumed and doesn't call the destructor for the string allocator
  (See `QCBORDecode_SetMemPool`()).

  When this is called before all input bytes are consumed, @ref
  QCBOR_ERR_EXTRA_BYTES will be returned as QCBORDecode_Finish()
  does. For typical use of this, that particular error is disregarded.

  Decoding with the same `QCBORDecodeContext` can continue after
  calling this and this may be called many times.

  Another way to resume decoding is to call QCBORDecode_Init() with the
  bytes not decoded, but this only works on CBOR sequences when the
  decoding stopped with no open arrays, maps or byte strings.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\QCBORDecode_PartialFinish(pCtx := input_pCtx; puConsumed := input_puConsumed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_decode.c:2849](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2849) · [qcbor_decode.h:1231](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1231)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d951d800ddd3c79e).

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
